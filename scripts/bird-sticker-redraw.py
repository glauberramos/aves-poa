#!/usr/bin/env python3
"""Redraw bird stickers that came out bulky or wrong, with the OpenAI Images API.

Some huashu-bird-sticker stickers are rounder than the real bird (a ball-shaped Vermilion Flycatcher)
or miss a field mark (a dark bill on Golden-winged Cacique). This redraws them in the same pipeline as
glauberramos/mammal-stickers: a 2x2 board of iNaturalist reference photos plus a written description
goes to gpt-image-2.5-flare, which draws the bird on flat #D9D9D9 grey; the grey is cut away, a white
outline added, and the sticker saved at 1,000 px on the long side, in huashu's folder layout:
images/bird-stickers/<Order>/<Family>/<Genus_species>.webp. Review each result before keeping it.

Requires: numpy, requests, Pillow, and OPENAI_API_KEY in the environment or in .env.
Usage:    python3 scripts/bird-sticker-redraw.py                     every species in REDRAWS
          python3 scripts/bird-sticker-redraw.py Pyrocephalus_rubinus [--round 2] [--correction "..."]
          python3 scripts/bird-sticker-redraw.py --boards-only       reference boards only, no API call
          python3 scripts/bird-sticker-redraw.py Pyrocephalus_rubinus --finish .cache/bird-redraws/Pyrocephalus_rubinus/round1.png
Raw images, boards and prompts go to .cache/bird-redraws/<Genus_species>/ (gitignored).
"""
import argparse
import base64
import io
import json
import os
import pathlib
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
from PIL import Image, ImageFilter, ImageOps

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name == "scripts" else HERE  # works from scripts/ or from the folder holding stickers/
CACHE = ROOT / ".cache" / "bird-redraws"
OUT = ROOT / "images" / "bird-stickers"
UA = "birds-poa bird-sticker-redraw (python-requests)"
MODEL = "gpt-image-2.5-flare"
CANVAS = (1536, 1024)

# Order/Family follow huashu-bird-sticker (AviList), so a redraw can stand in for its sticker.
# "sex" is the plumage to draw; "marks" the field marks; "proportions" the measured shape (bill against
# head, tail against total length, wing tips, legs), as images/bird-stickers/GUIDELINES.md asks; "fix" what the
# huashu sticker got wrong, and what earlier redraw rounds got wrong.
REDRAWS = {
    "Pyrocephalus_rubinus": {
        "path": "Passeriformes/Tyrannidae", "en": "Vermilion Flycatcher", "sex": "adult male",
        "length": "13-14 cm, about 14 g",
        "marks": "brilliant scarlet crown (a short rounded crest, held flat), scarlet throat, breast and belly; "
        "blackish-brown mask from the bill through the eye to the nape; upperparts, wings and tail dark sooty brown; "
        "thin straight black bill; black legs.",
        "fix": "A slim, upright flycatcher with a sleek body, a normal-sized head and a tail as long as the body is "
        "deep; not a round fluffy ball, not a big head on a small body.",
    },
    "Chiroxiphia_caudata": {
        "path": "Passeriformes/Pipridae", "en": "Swallow-tailed Manakin", "sex": "adult male",
        "length": "14-15 cm including the tail streamers, about 25 g",
        "marks": "red crown patch; black forehead, face, throat and nape; body sky blue; wings black; tail blue "
        "with the two central tail feathers clearly elongated, projecting 1.5-2 cm beyond the rest as two "
        "pointed streamers; orange-pink legs; short dark bill.",
        "fix": "A compact but not spherical manakin: a small oval body, its depth about half its length from shoulder "
        "to tail base, a narrow chest and a defined neck, held at an angle on its perch; the two long central tail "
        "streamers must be visible.",
    },
    "Coryphospingus_cucullatus": {
        "path": "Passeriformes/Thraupidae", "en": "Red-crested Finch", "sex": "adult male",
        "length": "13-14 cm, about 15 g",
        "marks": "crown crimson, held flat as a red stripe bordered on each side by a black stripe; narrow white "
        "eye-ring; upperparts dark vinaceous red-brown; underparts rosy carmine-red; wings and tail dusky brown; "
        "conical grey bill.",
        "fix": "A slim, smooth-feathered small finch with the crest folded flat (no spiky raised crest); body depth "
        "about half its length from shoulder to tail base, chest not deep or pear-shaped, head small and round, "
        "narrower than the body.",
    },
    "Poospiza_nigrorufa": {
        "path": "Passeriformes/Thraupidae", "en": "Black-and-rufous Warbling Finch", "sex": "adult",
        "length": "15 cm, about 17 g",
        "marks": "head blackish-grey with a long white supercilium and a white moustache stripe; upperparts dark "
        "grey-brown; throat and breast rich rufous, centre of the belly white; flanks rufous; tail blackish with "
        "white tips to the outer feathers; slender pointed dark bill.",
        "fix": "A slender, long-tailed warbling finch with a small head and fine bill; not heavy or thrush-like.",
    },
    "Sporophila_caerulescens": {
        "path": "Passeriformes/Thraupidae", "en": "Double-collared Seedeater", "sex": "adult male",
        "length": "11 cm, about 10 g",
        "marks": "head and upperparts grey; black chin and throat with a white moustache stripe below the cheek; "
        "white half-collar across the lower throat; a black band across the breast; rest of the underparts white; "
        "short thick conical yellowish-horn bill.",
        "fix": "A tiny, compact seedeater with a short body, a short tail and a stubby bill; not a long, heavy "
        "sparrow-sized bird.",
    },
    "Camptostoma_obsoletum": {
        "path": "Passeriformes/Tyrannidae", "en": "Southern Beardless-Tyrannulet", "sex": "adult",
        "length": "10 cm, about 8 g",
        "marks": "greyish-olive upperparts with a small bushy crest, often raised; faint pale supercilium; two "
        "pale buff wing bars; throat and breast pale grey, belly pale yellow; short dark bill with a pale base to "
        "the lower mandible; tail often slightly cocked.",
        "fix": "A tiny, neat, slim tyrannulet with sleek plumage; not a fluffy round chick.",
    },
    "Veniliornis_spilogaster": {
        "path": "Piciformes/Picidae", "en": "White-spotted Woodpecker", "sex": "adult male",
        "length": "16-18 cm, about 40 g",
        "marks": "upperparts olive-brown, back and wings densely spotted and barred with whitish-buff; crown dark "
        "with fine red streaks on the male; white supercilium and white moustache stripe on a dark face; "
        "underparts olive-buff closely barred with whitish; tail dark, barred; straight chisel bill.",
        "fix": "Drawn as a woodpecker: the olive-green tone, not brown; perched upright with the body tilted back "
        "and the stiff tail pressed down as a prop, feet with two toes forward and two back; not standing like a thrush.",
    },
    "Cacicus_chrysopterus": {
        "path": "Passeriformes/Icteridae", "en": "Golden-winged Cacique", "sex": "adult male",
        "length": "19-21 cm, about 35 g",
        "marks": "glossy black overall with a short wispy nape crest; bright yellow wing-coverts forming a yellow "
        "shoulder patch; yellow rump; pale blue eye; long pointed bill pale bluish-ivory, not dark; long black tail.",
        "fix": "The bill pale bluish-ivory, never black or grey; the yellow rump visible between the folded wings "
        "and the tail; slim body.",
    },
    # Top 50 commonest birds of Porto Alegre (birds-porto-alegre.html order), reviewed Dec 2026.
    "Coereba_flaveola": {
        "path": "Passeriformes/Thraupidae", "en": "Bananaquit (southern Brazil, ssp. chloropyga)", "sex": "adult",
        "length": "10-11 cm, about 10 g",
        "marks": "crown and face blackish slate; a long bold white supercilium from the bill base to the nape, below "
        "the black crown; throat pale grey; breast and belly bright yellow, vent whitish; yellow rump; back and wings "
        "dark slate-grey with a small white patch at the base of the primaries; short dark tail; small red-pink spot "
        "of bare skin at the gape; short, slender, sharply decurved black bill; dark grey legs.",
        "fix": "The crown black (the white stripe is the supercilium, over the eye, not a stripe on top of the head); "
        "the bill short, about as long as the head, not a long sunbird bill; a small compact warbler-sized bird on "
        "short legs.",
    },
    "Vanellus_chilensis": {
        "path": "Charadriiformes/Charadriidae", "en": "Southern Lapwing (ssp. lampronotus)", "sex": "adult",
        "length": "32-37 cm, about 300 g",
        "marks": "head and neck pale grey; forehead, a stripe down the centre of the throat and a broad breast band "
        "black, the throat stripe joining the breast band; a thin wispy BLACK occipital crest from the back of the "
        "crown; red eye with a red eye-ring; bill pinkish-red at the base with a black tip; upperparts grey-brown "
        "with a bronze-purple-green iridescent shoulder patch; white belly; small red carpal spur at the bend of the "
        "wing; long dark-pink legs.",
        "fix": "The crest black, never white; the white belly cleanly below the black breast band.",
    },
    "Pygochelidon_cyanoleuca": {
        "path": "Passeriformes/Hirundinidae", "en": "Blue-and-white Swallow", "sex": "adult",
        "length": "12 cm, about 11 g",
        "marks": "upperparts glossy dark steel-blue from crown to rump; underparts clean white from chin to belly; "
        "undertail coverts black; flanks white with only a faint dusky edge; wings and tail blackish; tail short and "
        "slightly forked; tiny black bill; short dark legs.",
        "fix": "A small, slim swallow perched on a wire line: the body narrow and tapering from the shoulders to the "
        "tail like a torpedo, chest not rounded or deep; small flat head, short neck, long narrow pointed wings whose "
        "tips reach the tail tip; not a chunky martin or a big-headed ball; blue only on the upperparts.",
    },
    "Chaetura_meridionalis": {
        "path": "Apodiformes/Apodidae", "en": "Sick's Swift", "sex": "adult",
        "length": "13-14 cm, wingspan about 30 cm, about 22 g",
        "marks": "sooty blackish-brown overall; throat and upper breast paler grey-brown; rump and uppertail coverts "
        "paler greyish-brown; very short square tail with fine bare spine tips projecting from the feather shafts; "
        "tiny black bill; large dark eye.",
        "pose": "in flight, gliding, seen from below and slightly to the side, head toward the left of the frame; "
        "the long narrow wings stretched out stiffly in a shallow curved sickle shape with no bend at the wrist; "
        "feet tucked in, not visible; bill closed.",
        "fix": "A swift, not a swallow or a songbird: cigar-shaped body, very short square tail (no fanned tail, no "
        "fork), long stiff sickle wings, no visible neck.",
    },
    "Hylocharis_chrysura": {
        "path": "Apodiformes/Trochilidae", "en": "Gilded Sapphire (Gilded Hummingbird)", "sex": "adult",
        "length": "9-10 cm, about 4 g",
        "marks": "plumage glittering golden-green to bronze-green all over, including the crown, face and back; "
        "chin and upper throat cinnamon-rufous; belly greyish-green; tail rich coppery-gold to golden-rufous, "
        "rounded; straight bill coral-red with a black tip; small dark eye with a tiny white spot behind it; tiny "
        "dark feet.",
        "fix": "The head golden-green, not orange or rufous (only the chin is cinnamon); perched like a hummingbird, "
        "tiny feet almost hidden in the belly feathers, wings folded along the body.",
    },
    "Progne_tapera": {
        "path": "Passeriformes/Hirundinidae", "en": "Brown-chested Martin (ssp. fusca)", "sex": "adult",
        "length": "16-18 cm, about 35 g",
        "marks": "upperparts plain grey-brown; throat white; a broad grey-brown band across the breast; a line of "
        "dark brown drop-shaped spots down the centre of the lower breast below the band; belly and undertail white; "
        "wings and slightly forked tail dark brown; short dark bill; short dark legs.",
        "fix": "A slim martin with long pointed wings reaching the tail tip, small head, sleek body; not a round, "
        "puffed-up ball.",
    },
    "Colaptes_melanochloros": {
        "path": "Piciformes/Picidae", "en": "Green-barred Woodpecker", "sex": "adult male",
        "length": "26-28 cm, about 130 g",
        "marks": "forehead and crown black, nape red; face whitish-cream; red malar stripe edged black; throat "
        "whitish streaked black; underparts greenish-yellow with round black spots; back and wings olive-green "
        "barred black; rump pale yellow; tail blackish; long straight dark grey bill; grey legs.",
        "fix": "Drawn as a woodpecker perched upright on top of the invisible line, as on the flat top of a fence "
        "post: both feet gripping the line below the body, two toes forward and two back, the stiff tail pointing "
        "down and touching just behind the feet; feet never dangling or reaching forward. A slim body, neck "
        "visible, head not small; not a round body standing like a thrush.",
    },
    "Colaptes_campestris": {
        "path": "Piciformes/Picidae", "en": "Campo Flicker (southern form, campestroides)", "sex": "adult male",
        "length": "28-31 cm, about 160 g",
        "marks": "crown and nape black; face, sides of neck and upper breast golden-yellow; THROAT WHITE (the "
        "southern form found in Rio Grande do Sul), not black; male has a red-and-black malar stripe; back and wings "
        "barred black and buff-white; rump whitish barred; lower breast and belly whitish barred black; tail "
        "blackish; long, slightly decurved dark bill; grey legs.",
        "fix": "The throat white, never black; a slim, long-necked ground-feeding flicker standing upright on the "
        "ground line.",
    },
    "Icterus_pyrrhopterus": {
        "path": "Passeriformes/Icteridae", "en": "Variable Oriole (Epaulet Oriole)", "sex": "adult",
        "length": "20 cm, about 30 g",
        "marks": "entirely black, slightly glossy; a chestnut-red shoulder patch on the lesser wing coverts, at the "
        "bend of the wing where the wing meets the body; slender, sharply pointed, slightly decurved black bill; dark "
        "eye; long graduated black tail; dark legs.",
        "fix": "A slim oriole with a fine pointed bill, not a crow or cowbird bill; the chestnut patch at the "
        "shoulder, at the leading edge of the folded wing, not in the middle of the wing.",
    },
    "Turdus_leucomelas": {
        "path": "Passeriformes/Turdidae", "en": "Pale-breasted Thrush", "sex": "adult",
        "length": "22-24 cm, about 65 g",
        "marks": "head and nape grey, clearly greyer than the olive-brown back and wings; throat whitish streaked "
        "dark brown; breast pale greyish-buff, belly white; wings with warmer rufous-brown edges; bill dull yellowish "
        "with a darker culmen; narrow dull eye-ring; grey-brown legs.",
        "fix": "The grey head contrasting with the brown back; only the throat (chin to upper throat) is white "
        "with dark streaks, the breast below it plain unstreaked pale grey-brown, the belly white; a slim thrush.",
    },
}

# Shape of each bird, measured against its own head and total length (GUIDELINES.md section 2), from the
# reference photos and field-guide measurements. "Tail" is the share of total length, bill tip to tail tip.
PROPORTIONS = {
    "Pyrocephalus_rubinus": "head small and rounded; bill thin, flat and straight, about two-thirds of the head "
    "length; tail about 40% of total length, square; wing tips reach a third of the way down the tail; visible "
    "tarsus short and thin.",
    "Chiroxiphia_caudata": "compact but with a defined neck; bill very short, under half the head length; tail "
    "short except the two central feathers projecting 1.5-2 cm beyond the rest; short legs, visible tarsus no "
    "longer than the bill.",
    "Coryphospingus_cucullatus": "head medium; conical bill about two-thirds of the head length; tail about 40% "
    "of total length; wing tips reach the base of the tail; visible tarsus short.",
    "Poospiza_nigrorufa": "small head; fine pointed bill about two-thirds of the head length; long tail, about "
    "45% of total length; slim body; visible tarsus short.",
    "Sporophila_caerulescens": "short stubby bill, deep at the base, about half the head length; rounded head; "
    "tail about 40% of total length; short body; visible tarsus short.",
    "Camptostoma_obsoletum": "tiny bill, under half the head length; slim body; tail about 40% of total length; "
    "wing tips reach the base of the tail; visible tarsus short and thin.",
    "Veniliornis_spilogaster": "straight chisel bill about as long as the head; tail about a third of total "
    "length, stiff and pointed; neck visible; short legs, two toes forward and two back.",
    "Cacicus_chrysopterus": "long, sharply pointed conical bill, longer than the head; slim body; long tail, "
    "about 45% of total length; visible tarsus medium.",
    "Coereba_flaveola": "bill about as long as the head, thin and decurved; short tail, about a third of total "
    "length; compact but slim body; short legs, visible tarsus no longer than the bill.",
    "Vanellus_chilensis": "short bill, about two-thirds of the head length; rounded head with the thin crest "
    "about as long as the head; long legs, the bare tarsus about as long as the body is deep; folded wing tips "
    "reach the tail tip; tail short.",
    "Pygochelidon_cyanoleuca": "small flat head; tiny bill with a wide gape; long pointed wings whose tips reach "
    "or pass the tail tip; tail short and slightly forked; tiny legs, almost hidden, the bird sits low on the line.",
    "Chaetura_meridionalis": "cigar-shaped body; small head with no visible neck; very short square tail, under "
    "a fifth of total length; wings long and narrow, each wing longer than the body.",
    "Hylocharis_chrysura": "straight bill about one and a half times the head length; head small; tail rounded, "
    "about a third of total length; folded wings reach about the tail tip; tiny feet almost hidden.",
    "Progne_tapera": "small head; short broad-based bill; long pointed wings whose tips reach the tail tip; tail "
    "slightly forked, about a third of total length; tiny legs, almost hidden, the bird sits low on the line.",
    "Colaptes_melanochloros": "straight bill slightly longer than the head; neck visible; tail about a third of "
    "total length, stiff and pointed; slim body; short legs, two toes forward and two back.",
    "Colaptes_campestris": "long, slightly decurved bill, about one and a quarter times the head length; long "
    "neck; tail about a third of total length; legs medium, visible tarsus about as long as the bill.",
    "Icterus_pyrrhopterus": "slender pointed bill about as long as the head; slim body; long graduated tail, "
    "about 45% of total length; visible tarsus short.",
    "Turdus_leucomelas": "bill about two-thirds of the head length; rounded head of normal size; slim body; tail "
    "about 40% of total length; legs medium, visible tarsus about one and a half times the bill length.",
}

# The pose every sticker is drawn in (GUIDELINES.md section 4), unless a species gives its own "pose".
POSE = ("head toward the left of the frame, side view, camera at the bird's eye level, body turned slightly toward "
        "the viewer; perched upright as on an invisible horizontal line, both feet gripping that line; wings folded; "
        "bill closed.")

# Reference photos: iNaturalist observations (research grade, CC-licensed), picked by hand from the
# most-faved ones for a clear side view of the plumage drawn: no nests, birds in hand or wrong sex.
REFERENCES = {
    "Pyrocephalus_rubinus": [246625629, 313860536, 300803054, 42546184],
    "Chiroxiphia_caudata": [301604710, 214686195, 249578984, 143124269],
    "Coryphospingus_cucullatus": [343742955, 146241406, 333435969, 32141087],
    "Poospiza_nigrorufa": [253071833, 270201462, 179406860, 293149664],
    "Sporophila_caerulescens": [144197621, 323025139, 331165050, 255700333],
    "Camptostoma_obsoletum": [322489141, 295255010, 200714766, 55738363],
    "Veniliornis_spilogaster": [251508841, 79181477, 163892117, 300242959],
    "Cacicus_chrysopterus": [228033954, 400793145, 25010039, 100402804],
    "Coereba_flaveola": [141061664, 69633067, 86873590, 37576867],
    "Vanellus_chilensis": [207334215, 324726110, 140600915, 145504896],
    "Pygochelidon_cyanoleuca": [85679338, 316505663, 154712130, 360775157],
    "Chaetura_meridionalis": [140140119, 255253051, 418814558, 406133493],
    "Hylocharis_chrysura": [24817824, 410921929, 37595780, 39683476],
    "Progne_tapera": [252543015, 225134761, 26003284, 329621293],
    "Colaptes_melanochloros": [294991878, 309793328, 79396363, 407122345],
    "Colaptes_campestris": [402575051, 274647041, 106030457, 417642218],  # Rio Grande do Sul, white-throated
    "Icterus_pyrrhopterus": [393587697, 287730648, 262069024, 379217281],
    "Turdus_leucomelas": [393625800, 406154632, 418293198, 407905562],
}

GUIDELINES = OUT / "GUIDELINES.md"


def guideline_rules():
    """The 'Prompt rules' block of images/bird-stickers/GUIDELINES.md, sent with every generation."""
    text = GUIDELINES.read_text()
    m = re.search(r"<!-- prompt-rules:start -->\n(.*?)<!-- prompt-rules:end -->", text, re.S)
    if not m:
        sys.exit(f"No prompt-rules block in {GUIDELINES}")
    return m.group(1).strip()


PROMPT = """Image 1: reference photos of this species (several combined). Use them only to check plumage,
markings, bill, eye, legs, tail and proportions; pose and angle follow the written rules, don't copy the
photos; don't draw branches, watermarks, text, rings, tags or people from the photos.

1536x1024 landscape canvas. Draw only one bird, complete and centred, with space all around; bill, feet and
tail tip inside the frame.

{rules}

Pose: {pose}

This bird: {en}, {sci}. Draw the {sex}. Size: {length}.
Field marks: {marks}
Proportions: {proportions}
Body and shape (must be shown): {fix}"""


def api_key():
    if os.environ.get("OPENAI_API_KEY"):
        return os.environ["OPENAI_API_KEY"]
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("OPENAI_API_KEY="):
                return line.split("=", 1)[1].strip()
    sys.exit("Set OPENAI_API_KEY or put it in .env")


def get(url, **kw):
    for attempt in range(5):
        r = requests.get(url, timeout=60, headers={"User-Agent": UA}, **kw)
        if r.status_code not in (429, 503):
            r.raise_for_status()
            return r
        time.sleep(10 * (attempt + 1))
    r.raise_for_status()


def board(stem):
    """2x2 board of the first photo of each observation in REFERENCES[stem], cached."""
    out = CACHE / stem / "board.jpg"
    if out.exists():
        return out.read_bytes()
    ids = REFERENCES[stem]
    obs = get("https://api.inaturalist.org/v1/observations", params={"id": ",".join(map(str, ids))}).json()["results"]
    obs.sort(key=lambda o: ids.index(o["id"]))
    photos = [o["photos"][0] for o in obs]
    for p in photos:
        p["medium_url"] = p["url"].replace("/square.", "/medium.")
    cell = (CANVAS[0] // 2, CANVAS[1] // 2)
    grid = Image.new("RGB", CANVAS, (255, 255, 255))
    credits = []
    for i, p in enumerate(photos):
        im = Image.open(io.BytesIO(get(p["medium_url"].replace("/medium.", "/large.")).content)).convert("RGB")
        grid.paste(ImageOps.fit(im, cell, Image.LANCZOS), ((i % 2) * cell[0], (i // 2) * cell[1]))
        credits.append(f"{p.get('attribution')} (iNaturalist photo {p['id']})")
    out.parent.mkdir(parents=True, exist_ok=True)
    grid.thumbnail((768, 768), Image.LANCZOS)  # 768 px costs about half the image tokens, no visible loss
    grid.save(out, "JPEG", quality=88)
    (out.parent / "references.txt").write_text("\n".join(credits) + "\n")
    return out.read_bytes()


def generate(stem, round_no, corrections):
    s = {**REDRAWS[stem], "proportions": PROPORTIONS[stem]}
    prompt = PROMPT.format(sci=stem.replace("_", " "), rules=guideline_rules(), **{"pose": POSE, **s})
    if corrections:
        prompt += "\n\nCorrections (these win over anything above):\n" + "\n".join(f"- {c}" for c in corrections)
    folder = CACHE / stem
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"round{round_no}.prompt.txt").write_text(prompt)
    files = [("image[]", ("board.jpg", board(stem), "image/jpeg"))]
    data = {"model": MODEL, "prompt": prompt, "size": f"{CANVAS[0]}x{CANVAS[1]}", "quality": "medium", "n": "1"}
    for attempt in range(5):
        try:
            r = requests.post("https://api.openai.com/v1/images/edits",
                              headers={"Authorization": f"Bearer {api_key()}"}, data=data, files=files, timeout=600)
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            time.sleep(15 * (attempt + 1))
            continue
        # Retry rate limits and server errors; out-of-credit errors are final.
        if r.status_code < 500 and not (r.status_code == 429 and "quota" not in r.text and "billing" not in r.text):
            break
        time.sleep(20 * (attempt + 1))
    if r.status_code != 200:
        raise SystemExit(f"{stem}: HTTP {r.status_code}: {r.text[:300]}")
    png = folder / f"round{round_no}.png"
    png.write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
    return png


# --- Cut-out, as in mammal-stickers/scripts/finish.py: flood the flat grey from the border. ---
BACKGROUND = np.array([0xD9, 0xD9, 0xD9], float)
LONG_SIDE, OUTLINE, THIN = 1000, 0.011, 5  # outline about 11 px at 1,000 px, like huashu-bird-sticker


def local_std(lum, k):
    pad = np.pad(lum, k // 2, mode="edge")
    c1 = np.pad(pad.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    c2 = np.pad((pad**2).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    h, w = lum.shape

    def box(c):
        return c[k:k + h, k:k + w] - c[:h, k:k + w] - c[k:k + h, :w] + c[:h, :w]

    return np.sqrt(np.maximum(box(c2) / k**2 - (box(c1) / k**2) ** 2, 0))


def grow(seed, within):
    while True:
        g = seed.copy()
        g[1:, :] |= seed[:-1, :]
        g[:-1, :] |= seed[1:, :]
        g[:, 1:] |= seed[:, :-1]
        g[:, :-1] |= seed[:, 1:]
        g &= within
        if (g == seed).all():
            return g
        seed = g


def cut_out(img):
    rgb = np.asarray(img.convert("RGB"), float)
    dist = np.linalg.norm(rgb - BACKGROUND, axis=2)
    flat = (dist < 18) & (local_std(rgb.mean(axis=2), 5) < 1.2)
    seed = np.zeros_like(flat)
    seed[0, :], seed[-1, :], seed[:, 0], seed[:, -1] = flat[0, :], flat[-1, :], flat[:, 0], flat[:, -1]
    bg = grow(seed, flat)
    rest = flat & ~bg  # enclosed grey (between legs and tail), if large enough not to be a fleck
    while rest.any():
        y, x = np.argwhere(rest)[0]
        one = np.zeros_like(rest)
        one[y, x] = True
        comp = grow(one, rest)
        rest &= ~comp
        if comp.sum() >= 0.0004 * flat.size:
            bg |= comp
    rim = dist < 12  # the anti-aliased edge still close to grey: take 2 px of it, no grey fringe
    for _ in range(2):
        g = bg.copy()
        g[1:, :] |= bg[:-1, :]
        g[:-1, :] |= bg[1:, :]
        g[:, 1:] |= bg[:, :-1]
        g[:, :-1] |= bg[:, 1:]
        bg = g & (rim | bg)
    return Image.fromarray(np.where(bg, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))


def keep_main_body(alpha):
    """Drop specks not attached to the bird (a sliver of image border, a stray dot): keep only what is
    connected to the bird's core, found by eroding the mask. Works at half size for speed."""
    small = alpha.resize((alpha.width // 2, alpha.height // 2), Image.BILINEAR).point(lambda v: 255 if v > 8 else 0)
    core = np.asarray(small.filter(ImageFilter.MinFilter(15))) > 0
    if not core.any():
        return alpha
    keep = grow(core, np.asarray(small) > 0)
    keep = Image.fromarray((keep * 255).astype(np.uint8)).resize(alpha.size, Image.NEAREST).filter(ImageFilter.MaxFilter(5))
    return Image.fromarray(np.minimum(np.asarray(alpha), np.asarray(keep)))


def finish(png, stem):
    img = Image.open(png)
    alpha = keep_main_body(cut_out(img))
    bird = img.convert("RGBA")
    bird.putalpha(alpha)
    box = alpha.point(lambda a: 255 if a > 8 else 0).getbbox()
    if not box:
        raise SystemExit("Nothing left after removing the background: is it flat #D9D9D9 grey?")
    bird = bird.crop(box)
    pad = round(LONG_SIDE * OUTLINE) + 4
    scale = (LONG_SIDE - 2 * pad) / max(bird.size)
    bird = bird.resize((round(bird.width * scale), round(bird.height * scale)), Image.LANCZOS)
    canvas = Image.new("RGBA", (bird.width + 2 * pad, bird.height + 2 * pad), (0, 0, 0, 0))
    canvas.paste(bird, (pad, pad), bird)
    a = canvas.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    a = a.filter(ImageFilter.MinFilter(THIN)).filter(ImageFilter.MaxFilter(THIN))
    width = round(LONG_SIDE * OUTLINE)
    for _ in range(width):
        a = a.filter(ImageFilter.MaxFilter(3))
    a = a.filter(ImageFilter.GaussianBlur(width * 0.6)).point(lambda v: 255 if v > 100 else 0)
    outline = Image.new("RGBA", canvas.size, (255, 255, 255, 0))
    outline.putalpha(a.filter(ImageFilter.GaussianBlur(0.7)))
    out = OUT / REDRAWS[stem]["path"] / f"{stem}.webp"
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.alpha_composite(outline, canvas).save(out, "WEBP", quality=88, method=6)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("species", nargs="*", help="Genus_species (default: all in REDRAWS)")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--correction", action="append", default=[])
    ap.add_argument("--boards-only", action="store_true")
    ap.add_argument("--finish", help="cut out this generated image instead of generating")
    a = ap.parse_args()
    stems = a.species or list(REDRAWS)
    for stem in stems:
        if stem not in REDRAWS:
            sys.exit(f"{stem} is not in REDRAWS")
    if a.finish:
        print(finish(a.finish, stems[0]).relative_to(ROOT))
        return
    if a.boards_only:
        for stem in stems:
            board(stem)
            print(CACHE.relative_to(ROOT) / stem / "board.jpg")
        return

    def one(stem):
        png = generate(stem, a.round, a.correction)
        return f"{png.relative_to(ROOT)} -> {finish(png, stem).relative_to(ROOT)}"

    with ThreadPoolExecutor(4) as pool:
        for line in pool.map(one, stems):
            print(line)


if __name__ == "__main__":
    main()
