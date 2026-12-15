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
          python3 scripts/bird-sticker-redraw.py Pyrocephalus_rubinus --add-perch   add its perch, keeping the bird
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
from PIL import Image, ImageChops, ImageFilter, ImageOps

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
    # Top 50 commonest birds of Porto Alegre (index.html order), reviewed Dec 2026.
    "Coereba_flaveola": {
        "path": "Passeriformes/Thraupidae", "en": "Bananaquit (southern Brazil, ssp. chloropyga)", "sex": "adult",
        "length": "10-11 cm, about 10 g",
        "marks": "crown and face blackish slate; a long bold white supercilium from the bill base to the nape, below "
        "the black crown; throat pale grey; breast and belly bright yellow, vent whitish; yellow rump; back and wings "
        "dark slate-grey with a small white patch at the base of the primaries; short dark tail; small red-pink spot "
        "of bare skin at the gape; short, slender, sharply decurved black bill; dark grey legs.",
        "fix": "The crown black (the white stripe is the supercilium, over the eye, not a stripe on top of the head); "
        "the bill short, a little shorter than the head, fairly deep at the base and tapering quickly to a fine "
        "point, its upper edge gently curved down along its length (not a long, thin, hooked sunbird or "
        "hummingbird bill); a small compact warbler-sized bird on short legs.",
    },
    "Vanellus_chilensis": {
        "path": "Charadriiformes/Charadriidae", "en": "Southern Lapwing (ssp. lampronotus)", "sex": "adult",
        "perch": "ground",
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
        "perch": "wire",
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
        "pose": "in flight, gliding, seen from directly below, the body horizontal with the head toward the left of the "
        "frame; both wings spread out to the sides, one toward the top of the frame and one toward the bottom, "
        "mirror images of each other across the body; each wing leaves the body at the shoulder, just behind the "
        "head, and sweeps BACK in a crescent, so both wing tips curve toward the tail, never forward past the head; "
        "the long narrow wings stiff, with no bend at the wrist; feet tucked in, not visible; bill closed.",
        "fix": "A swift, not a swallow or a songbird: cigar-shaped body, very short square tail (no fanned tail, no "
        "fork), long stiff sickle wings, no visible neck.",
    },
    "Hylocharis_chrysura": {
        "path": "Apodiformes/Trochilidae", "en": "Gilded Sapphire (Gilded Hummingbird)", "sex": "adult",
        "length": "9-10 cm, about 4 g",
        "marks": "plumage glittering golden-green to bronze-green all over, including the crown, face and back; "
        "only a small cinnamon-rufous chin patch right at the base of the bill (the throat below it golden-green, "
        "speckled like the breast); belly greyish-green; tail rich coppery-gold to golden-rufous, "
        "rounded; straight bill coral-red with a black tip; small dark eye with a tiny white spot behind it; tiny "
        "dark feet.",
        "fix": "The head and throat golden-green, not orange or rufous (only a small chin patch at the bill base is "
        "cinnamon); perched like a hummingbird, "
        "tiny feet almost hidden in the belly feathers, wings folded along the body. A tiny, slim hummingbird: the "
        "body a slender oval, its depth about a third of the bird's length without the bill, a small neat head; no "
        "deep chest or round belly, not bulkier than the real bird.",
    },
    "Progne_tapera": {
        "path": "Passeriformes/Hirundinidae", "en": "Brown-chested Martin (ssp. fusca)", "sex": "adult",
        "perch": "wire",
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
        "perch": "ground",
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
        "marks": "head and nape soft greyish-brown, only a little greyer than the olive-brown back and blending into "
        "it; throat whitish streaked "
        "dark brown; breast pale greyish-buff, belly white; wings with warmer rufous-brown edges; bill dull yellowish "
        "with a darker culmen; narrow dull eye-ring; grey-brown legs.",
        "fix": "The head a soft grey-brown that blends gradually into the brown back, as in the reference photos; "
        "not a blue-grey hood. Only the throat (chin to upper throat) is white "
        "with dark streaks, the breast below it plain unstreaked pale grey-brown, the belly white; a slim thrush.",
    },
    # The commonest birds of the page whose huashu sticker stands flat on the floor on long stilt legs, though the
    # bird lives perched (GUIDELINES.md section 4), reviewed Dec 2026.
    "Pitangus_sulphuratus": {
        "path": "Passeriformes/Tyrannidae", "en": "Great Kiskadee", "sex": "adult",
        "length": "21-24 cm, about 60 g",
        "marks": "crown black with a small yellow crown patch mostly hidden; a broad white supercilium from the forehead "
        "round to the nape, framing the black crown; broad black mask through the eye; white throat; underparts bright "
        "yellow; back olive-brown; wings and tail brown with rufous edges; heavy, straight, broad black bill with a "
        "slightly hooked tip; dark legs.",
        "fix": "A big-headed, sturdy flycatcher perched upright, but sleek, not round; perched, not standing on the floor.",
    },
    "Turdus_rufiventris": {
        "path": "Passeriformes/Turdidae", "en": "Rufous-bellied Thrush", "sex": "adult",
        "length": "25 cm, about 70 g",
        "marks": "head, back, wings and tail plain olive-brown; throat whitish streaked dark brown; breast greyish-brown; "
        "belly and undertail bright rufous-orange; bill dull yellow to yellow-orange; narrow yellow-orange eye-ring; "
        "grey-brown legs.",
        "fix": "A slim thrush perched on a twig, not standing on the floor on long legs.",
    },
    "Myiopsitta_monachus": {
        "path": "Psittaciformes/Psittacidae", "en": "Monk Parakeet", "sex": "adult",
        "length": "29 cm, about 100 g",
        "marks": "forehead, face, throat and breast pale grey, the breast feathers with paler scalloped edges; belly "
        "yellowish-green; nape, back and wing coverts bright green; flight feathers blue; long pointed green tail; "
        "short, deep, hooked bill pale orange-horn; dark eye; grey feet.",
        "fix": "A parrot perched on a twig, gripping it with two toes forward and two back; not standing on the floor.",
    },
    "Thraupis_sayaca": {
        "path": "Passeriformes/Thraupidae", "en": "Sayaca Tanager", "sex": "adult",
        "length": "16-17 cm, about 32 g",
        "marks": "head and underparts pale bluish-grey, belly paler; back greyish-blue; wing and tail feathers edged "
        "turquoise-blue, brightest on the wing coverts; short, thick, dark grey bill; dark eye; dark grey legs.",
        "fix": "A slim tanager perched on a twig, not standing on the floor on long legs.",
    },
    "Tyrannus_melancholicus": {
        "path": "Passeriformes/Tyrannidae", "en": "Tropical Kingbird", "sex": "adult",
        "length": "22 cm, about 38 g",
        "marks": "head grey with a dusky mask through the eye; throat pale grey-white; breast olive-yellow blending into "
        "a bright yellow belly; back greyish-olive; wings and tail dusky brown, the tail slightly notched; broad, flat, "
        "fairly long black bill; black legs.",
        "fix": "A slim kingbird perched upright on a twig or wire, not standing on the floor on long legs.",
    },
    "Troglodytes_musculus": {
        "path": "Passeriformes/Troglodytidae", "en": "Southern House Wren", "sex": "adult",
        "length": "11-12 cm, about 11 g",
        "marks": "upperparts warm brown, wings and tail barred dark brown; faint buff supercilium; underparts buff-brown, "
        "paler on the throat; thin, slightly decurved bill, dark above and pale below; pinkish-brown legs.",
        "fix": "A small, slender wren perched on a twig with its short barred tail cocked up, the body narrow, its depth "
        "about half its length, not a round ball; not a long-legged bird standing on the floor.",
    },
    "Brotogeris_chiriri": {
        "path": "Psittaciformes/Psittacidae", "en": "Yellow-chevroned Parakeet", "sex": "adult",
        "length": "22-25 cm, about 70 g",
        "marks": "entirely green, yellower on the underparts and face; a bright yellow band along the folded wing (the "
        "greater coverts); long pointed green tail; small hooked bill pale ivory-horn; narrow bare white eye-ring; "
        "pinkish feet.",
        "fix": "A slim parakeet perched on a twig, gripping it with two toes forward and two back; not "
        "standing on the floor. The pointed tail as in the reference photos, about 40% of the bird's length, "
        "not a long streamer.",
    },
    "Passer_domesticus": {
        "path": "Passeriformes/Passeridae", "en": "House Sparrow", "sex": "adult male",
        "length": "15 cm, about 28 g",
        "marks": "crown grey; a broad chestnut band from behind the eye to the nape; white cheeks; black lores and black "
        "bib on throat and upper breast; back and wings warm brown streaked black, a white wing bar; rump grey; "
        "underparts pale grey; short conical black bill; pinkish-brown legs.",
        "fix": "A sparrow perched on a twig, not a long-legged bird standing on the floor.",
    },
    "Euphonia_chlorotica": {
        "path": "Passeriformes/Fringillidae", "en": "Purple-throated Euphonia", "sex": "adult male",
        "length": "10 cm, about 10 g",
        "marks": "head, throat and upperparts glossy blue-black with a violet sheen; a yellow forecrown patch reaching "
        "just over the eye; underparts bright yellow from the breast down; white patches on the underside of the "
        "outer tail feathers; short stubby dark bill; dark legs.",
        "fix": "A tiny, compact euphonia with a short tail, perched on a twig; not standing on the floor.",
    },
    "Setophaga_pitiayumi": {
        "path": "Passeriformes/Parulidae", "en": "Tropical Parula", "sex": "adult male",
        "length": "11 cm, about 7 g",
        "marks": "upperparts blue-grey with an olive-green patch on the back; black lores and a dark mask; two white wing "
        "bars; throat and breast bright yellow, washed orange-tawny across the breast; belly and vent white; fine "
        "pointed bill, dark above and pale below; legs yellowish-brown.",
        "fix": "A tiny, slim warbler perched on a twig, not standing on the floor on long legs.",
    },
    "Turdus_amaurochalinus": {
        "path": "Passeriformes/Turdidae", "en": "Creamy-bellied Thrush", "sex": "adult male",
        "length": "22 cm, about 60 g",
        "marks": "upperparts plain grey-brown; dark lores; throat white streaked dark brown; breast pale grey-brown; belly "
        "creamy white; bill bright yellow; grey legs.",
        "fix": "A slim thrush perched relaxed and low over its feet, legs bent, only a short piece of tarsus visible; "
        "dark streaks only on the white throat, the breast plain pale grey-brown; not standing on the floor on long "
        "legs.",
    },
    "Cyclarhis_gujanensis": {
        "path": "Passeriformes/Vireonidae", "en": "Rufous-browed Peppershrike (southern form, ochrocephala)",
        "sex": "adult",
        "length": "15-16 cm, about 29 g",
        "marks": "head grey with a dull chestnut forehead and a narrow chestnut eyebrow over the eye (not a broad, "
        "bright cap); back, wings and tail olive-green; throat and "
        "breast yellow; belly whitish-grey; orange eye; heavy, deep, laterally compressed bill, pale pinkish-horn, "
        "its upper edge curving down only at the very end into a tiny hooked tip; pinkish-grey legs.",
        "fix": "A big-headed but sleek vireo perched on a twig; not a heavy, round bird standing on the floor. The "
        "bill as in the reference photos: deep and stout, with only a tiny hook at the tip that barely overhangs "
        "the lower mandible; not a raptor-like hooked beak.",
    },
    # The next 20 commonest whose huashu sticker stands on the floor though the bird lives perched, Dec 2026.
    "Rauenia_bonariensis": {
        "path": "Passeriformes/Thraupidae", "en": "Blue-and-yellow Tanager", "sex": "adult male",
        "length": "16-18 cm, about 33 g",
        "marks": "head and nape blue-grey with black lores and a black area round the eye; back blackish; rump"
        " orange-yellow; throat and breast bright orange blending into a yellow belly; wings and tail"
        " blackish edged blue-grey; short thick dark grey bill; dark grey legs.",
        "fix": "A slim tanager perched on a twig, not standing on the floor on long legs.",
    },
    "Chlorostilbon_lucidus": {
        "path": "Apodiformes/Trochilidae", "en": "Glittering-bellied Emerald", "sex": "adult male",
        "length": "8-10 cm, about 3 g",
        "marks": "glittering green all over, golden-green above, brighter blue-green on the throat and breast;"
        " straight bill coral red with a black tip; forked tail steel blue-black; tiny dark feet.",
        "fix": "A tiny hummingbird perched on a twig, wings folded along the body, tiny feet almost hidden; "
        "not standing on the floor.",
    },
    "Basileuterus_culicivorus": {
        "path": "Passeriformes/Parulidae", "en": "Golden-crowned Warbler", "sex": "adult",
        "length": "12-13 cm, about 10 g",
        "marks": "head grey with a bold striped crown: a broad dull ochre-yellow central crown stripe (not bright "
        "orange) between two broad black stripes that run from the bill base back to the nape; below them a long "
        "pale grey-white supercilium; a thin dark grey line through the eye; grey cheeks; upperparts olive-grey; "
        "throat and underparts bright yellow; thin dark bill; pinkish legs.",
        "fix": "A tiny slim warbler perched on a twig, not standing on the floor on long legs. The head stripes as "
        "in the reference photos: broad black crown stripes as wide as the dull ochre-yellow centre stripe, a "
        "long pale supercilium, a thin dark eye line.",
    },
    "Amazona_aestiva": {
        "path": "Psittaciformes/Psittacidae", "en": "Turquoise-fronted Amazon", "sex": "adult",
        "length": "35-37 cm, about 400 g",
        "marks": "green overall, the nape and back feathers edged dark giving a scaled look; forehead "
        "turquoise-blue; face and crown yellow; a red patch at the bend of the folded wing; short "
        "square green tail; heavy, strongly hooked dark grey bill; orange eye in a pale grey "
        "eye-ring; grey feet.",
        "fix": "A parrot perched on a twig, gripping it with two toes forward and two back; not standing on "
        "the floor.",
    },
    "Tyrannus_savana": {
        "path": "Passeriformes/Tyrannidae", "en": "Fork-tailed Flycatcher", "sex": "adult male",
        "length": "37-41 cm including the tail, body about 14 cm, about 30 g",
        "marks": "black cap down to below the eye; back pale grey; underparts white; wings dark brown; "
        "extremely long, deeply forked black tail, the two outer feathers long thin streamers; black "
        "bill; black legs.",
        "fix": "A slim flycatcher perched on a twig, not standing on the floor; the long tail streamers must"
        " be shown in full, trailing behind and down.",
    },
    "Cranioleuca_obsoleta": {
        "path": "Passeriformes/Furnariidae", "en": "Olive Spinetail", "sex": "adult",
        "length": "13-14 cm, about 13 g",
        "marks": "upperparts olive-brown; crown dull rufous-brown; buff supercilium; wings rufous; graduated "
        "rufous tail, held closed and narrow, its tips only slightly pointed; underparts pale olive-buff; thin "
        "pointed bill; grey legs.",
        "fix": "A slim spinetail perched on a twig, not standing on the floor on long legs. The tail as in the "
        "reference photos: about as long as the body, closed and narrow, not fanned out into long spiky feathers.",
    },
    "Elaenia_flavogaster": {
        "path": "Passeriformes/Tyrannidae", "en": "Yellow-bellied Elaenia", "sex": "adult",
        "length": "15-16 cm, about 25 g",
        "marks": "upperparts olive-grey; a bushy, ragged crest, usually raised, showing some white in the "
        "centre; narrow white eye-ring; two whitish wing bars; throat greyish-white; breast "
        "olive-grey; belly pale yellow; small dark bill with a pinkish base to the lower mandible; "
        "dark legs.",
        "fix": "A slim elaenia perched on a twig, not standing on the floor on long legs.",
    },
    "Synallaxis_spixi": {
        "path": "Passeriformes/Furnariidae", "en": "Chicli Spinetail", "sex": "adult",
        "length": "16 cm, about 13 g",
        "marks": "crown and wing coverts rufous; face and underparts grey; a black throat patch speckled "
        "white; back grey-brown; long graduated dark grey-brown tail of narrow pointed feathers; thin"
        " dark bill; grey legs.",
        "fix": "A small, slim spinetail perched on a twig, not standing on the floor.",
    },
    "Piaya_cayana": {
        "path": "Cuculiformes/Cuculidae", "en": "Squirrel Cuckoo", "sex": "adult",
        "length": "40-48 cm, about 100 g",
        "marks": "upperparts rufous-chestnut; throat and breast pinkish-cinnamon; belly grey; very long "
        "graduated tail, rufous above, black below with broad white tips; slightly curved lime-yellow"
        " bill; a small dark-red eye in a narrow ring of bare red skin (the southern Brazilian form), drawn "
        "naturalistically, not a bright round cartoon eye; grey legs.",
        "fix": "A slim, long-tailed cuckoo perched on a twig, the long tail hanging down behind; not "
        "standing on the floor. The eye small and natural as in the reference photos: a dark-red iris with a "
        "black pupil in a narrow ring of bare red skin, no yellow or green ring, no big shiny highlight.",
    },
    "Elaenia_parvirostris": {
        "path": "Passeriformes/Tyrannidae", "en": "Small-billed Elaenia", "sex": "adult",
        "length": "14-15 cm, about 15 g",
        "marks": "upperparts olive-brown; head rounded with no obvious crest; conspicuous white eye-ring; two "
        "or three white wing bars; throat and breast pale grey; belly whitish washed faintly yellow; "
        "small dark bill; dark legs.",
        "fix": "A slim elaenia perched on a twig, not standing on the floor on long legs; the bold, complete white "
        "eye-ring clearly visible, the field mark that sets it apart from other elaenias.",
    },
    "Thamnophilus_caerulescens": {
        "path": "Passeriformes/Thamnophilidae", "en": "Variable Antshrike (southern form, gilvigaster)", "sex": "adult male",
        "length": "14-15 cm, about 20 g",
        "marks": "crown black; face, back and breast grey; wings black with white wing bars and white-spotted "
        "coverts; tail black with white tips; lower belly and vent buff-ochre; stout, fairly straight "
        "grey-black bill with only a tiny hook at the very tip; grey legs.",
        "fix": "A compact antshrike perched on a twig, not standing on the floor on long legs. The bill as in the "
        "reference photos: stout and fairly straight, with only a tiny hook at the tip that barely overhangs the "
        "lower mandible; not a long, strongly hooked, raptor-like beak.",
    },
    "Geothlypis_velata": {
        "path": "Passeriformes/Parulidae", "en": "Southern Yellowthroat", "sex": "adult male",
        "length": "13-14 cm, about 13 g",
        "marks": "a black mask from the forehead through the eyes to the cheeks, bordered above by a grey "
        "crown; upperparts olive; underparts bright yellow; thin dark bill; pinkish legs.",
        "fix": "A small slim warbler perched on a twig, not standing on the floor on long legs.",
    },
    "Progne_chalybea": {
        "path": "Passeriformes/Hirundinidae", "en": "Grey-breasted Martin", "sex": "adult male",
        "perch": "wire",
        "length": "18-20 cm, about 40 g",
        "marks": "upperparts glossy steel-blue; throat and breast grey-brown; belly white; wings and slightly "
        "forked tail blackish; short broad black bill; tiny dark legs.",
        "fix": "A slim martin sitting low on a wire line, long pointed wings reaching the tail tip; not "
        "standing on the floor.",
    },
    "Certhiaxis_cinnamomeus": {
        "path": "Passeriformes/Furnariidae", "en": "Yellow-chinned Spinetail", "sex": "adult",
        "length": "14-15 cm, about 15 g",
        "marks": "crown, upperparts, wings and tail rufous-cinnamon; greyish-white supercilium and a dark line"
        " through the eye; underparts white; a tiny yellow chin spot; graduated tail with spiny tips;"
        " thin dark bill; grey legs.",
        "fix": "A slim spinetail perched on a twig, not standing on the floor on long legs.",
    },
    "Ortalis_squamata": {
        "path": "Galliformes/Cracidae", "en": "Scaled Chachalaca", "sex": "adult",
        "length": "50-55 cm, about 500 g",
        "marks": "head and neck grey; neck and breast feathers scaled with pale edges; back and wings "
        "olive-brown; belly grey-brown; long broad graduated tail dark olive with rufous-chestnut "
        "tips to the outer feathers; small bare red throat patch; small grey bill; grey legs.",
        "fix": "A slim, long-necked chachalaca perched on a branch, the long tail hanging down behind; not "
        "standing on the floor.",
    },
    "Microspingus_cabanisi": {
        "path": "Passeriformes/Thraupidae", "en": "Grey-throated Warbling Finch", "sex": "adult",
        "length": "14-15 cm, about 15 g",
        "marks": "head and upperparts grey; long white supercilium; throat pale grey; breast sides and flanks "
        "rufous-orange; centre of the belly white; tail grey with white outer edges; thin pointed "
        "dark bill; grey legs.",
        "fix": "A slender warbling finch perched on a twig, not standing on the floor on long legs.",
    },
    "Serpophaga_subcristata": {
        "path": "Passeriformes/Tyrannidae", "en": "White-crested Tyrannulet", "sex": "adult",
        "length": "10-11 cm, about 6 g",
        "marks": "head grey with a small, slightly bushy crest; a small white patch in the centre of the crown, "
        "mostly hidden, showing only as a short white streak on top of the head; a short white stripe from the bill "
        "to just over the eye, with a thin dark line through the eye; back olive-grey; two pale wing bars; throat "
        "and breast pale grey; belly pale yellow; tiny black bill; black legs.",
        "fix": "A tiny slim tyrannulet perched on a twig, not standing on the floor on long legs. The white crown "
        "patch small and mostly flat, a short white streak on top of the grey crown as in the reference photos; "
        "not a big spiky white crest.",
    },
    "Chloroceryle_amazona": {
        "path": "Coraciiformes/Alcedinidae", "en": "Amazon Kingfisher", "sex": "adult male",
        "length": "29-30 cm, about 110 g",
        "marks": "upperparts dark oily green with a shaggy crest; white collar and throat; broad "
        "rufous-chestnut breast band; belly white with green streaks on the flanks; very long, heavy,"
        " straight black dagger bill; short dark tail; tiny dark feet.",
        "fix": "A kingfisher perched upright on a twig, tiny feet gripping it; not standing on the floor.",
    },
    "Empidonomus_varius": {
        "path": "Passeriformes/Tyrannidae", "en": "Variegated Flycatcher", "sex": "adult",
        "length": "18 cm, about 27 g",
        "marks": "dark brown crown; white supercilium and white moustache; broad dark mask through the eye; "
        "upperparts brown streaked darker; underparts pale yellowish-white heavily streaked brown; "
        "rump and tail edged rufous; short black bill; dark legs.",
        "fix": "A slim flycatcher perched on a twig, not standing on the floor on long legs.",
    },
    "Chlorophonia_cyanocephala": {
        "path": "Passeriformes/Fringillidae", "en": "Golden-rumped Euphonia", "sex": "adult male",
        "length": "10-11 cm, about 13 g",
        "marks": "crown and nape turquoise-blue; forehead, face, throat, back, wings and tail glossy "
        "blue-black; rump golden-yellow; underparts rich golden-orange; short stubby dark bill; dark "
        "legs.",
        "fix": "A tiny, compact euphonia with a short tail, perched on a twig; not standing on the floor.",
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
    "Coereba_flaveola": "bill a little shorter than the head, deep at the base and gently decurved; short tail, about a third of total "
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
    "Pitangus_sulphuratus": "head large and flat-crowned, as in the real bird; stout straight bill about as long as "
    "the head; tail about 35% of total length, square; wing tips reach a third of the way down the tail; short legs.",
    "Turdus_rufiventris": "bill about two-thirds of the head length; rounded head of normal size; slim body; tail about "
    "40% of total length; legs medium, visible tarsus about one and a half times the bill length.",
    "Myiopsitta_monachus": "large round head; short, deep, strongly hooked bill; long graduated pointed tail, about 45% "
    "of total length; short legs, feet with two toes forward and two back.",
    "Thraupis_sayaca": "short conical bill about half the head length; rounded head; tail about 40% of total length; "
    "slim body; visible tarsus short.",
    "Tyrannus_melancholicus": "broad flat bill about as long as the head; tail about 40% of total length, notched; wing "
    "tips reach a third of the way down the tail; short legs.",
    "Troglodytes_musculus": "thin bill about as long as the head; short tail, about 30% of total length, cocked up; "
    "compact body; legs medium and slender.",
    "Brotogeris_chiriri": "small round head; small hooked bill; pointed tail, about 40% of total length (no longer); slim body; "
    "short legs, feet with two toes forward and two back.",
    "Passer_domesticus": "conical bill about two-thirds of the head length; rounded head; tail about 35% of total "
    "length; compact but not round body; visible tarsus short.",
    "Euphonia_chlorotica": "stubby bill about half the head length; short tail, about 25% of total length; compact "
    "small body; short legs.",
    "Setophaga_pitiayumi": "fine pointed bill about two-thirds of the head length; tail about 35% of total length; "
    "slim body; short legs.",
    "Turdus_amaurochalinus": "bill about two-thirds of the head length; rounded head of normal size; slim body; tail "
    "about 40% of total length; legs medium, visible tarsus about one and a half times the bill length.",
    "Cyclarhis_gujanensis": "large head, but in proportion; heavy deep bill about two-thirds of the head length, with only a tiny hooked tip; tail "
    "about 40% of total length; sleek body; short legs.",
    "Rauenia_bonariensis": "short thick conical bill about half the head length; rounded head; tail about 40% of total "
    "length; slim body; visible tarsus short.",
    "Chlorostilbon_lucidus": "straight bill about one and a quarter times the head length; small head; forked tail about a "
    "third of total length; folded wings reach about the tail tip; tiny feet almost hidden.",
    "Basileuterus_culicivorus": "fine pointed bill about two-thirds of the head length; tail about 40% of total length; slim "
    "body; visible tarsus short.",
    "Amazona_aestiva": "large head; heavy, deep, hooked bill; short square tail, about 30% of total length; stocky but "
    "not round body; short legs, feet with two toes forward and two back.",
    "Tyrannus_savana": "flat bill about as long as the head; small body; the tail streamers about two-thirds of total "
    "length; short legs.",
    "Cranioleuca_obsoleta": "thin pointed bill about as long as the head; graduated tail about 40% of total length, held closed; slim "
    "body; short legs.",
    "Elaenia_flavogaster": "small bill about half the head length; tail about 40% of total length; wing tips reach a third "
    "of the way down the tail; slim body; short legs.",
    "Synallaxis_spixi": "thin bill about two-thirds of the head length; long graduated tail, about 50% of total length; "
    "slim body; short legs.",
    "Piaya_cayana": "bill about as long as the head, slightly curved; tail about 55% of total length; slim body; "
    "short legs, two toes forward and two back.",
    "Elaenia_parvirostris": "very small bill, under half the head length; rounded head; tail about 40% of total length; long "
    "wings reaching a third of the way down the tail; short legs.",
    "Thamnophilus_caerulescens": "stout bill about two-thirds of the head length, with only a tiny hook at the tip; tail about 40% of total length; compact "
    "body; short legs.",
    "Geothlypis_velata": "fine bill about two-thirds of the head length; tail about 40% of total length; slim body; "
    "visible tarsus short.",
    "Progne_chalybea": "small head; short broad-based bill; long pointed wings whose tips reach the tail tip; tail "
    "slightly forked, about a third of total length; tiny legs, almost hidden.",
    "Certhiaxis_cinnamomeus": "thin bill about as long as the head; graduated tail about 45% of total length; slim body; short "
    "legs.",
    "Ortalis_squamata": "small head; long thin neck; short bill, under half the head length; long broad tail, about 45% "
    "of total length; slim body; legs medium.",
    "Microspingus_cabanisi": "fine pointed bill about two-thirds of the head length; tail about 45% of total length; slim "
    "body; visible tarsus short.",
    "Serpophaga_subcristata": "tiny bill, under half the head length; tail about 45% of total length; slim body; short thin "
    "legs.",
    "Chloroceryle_amazona": "large head; straight dagger bill about one and a half times the head length; short tail, about a"
    " quarter of total length; tiny legs.",
    "Empidonomus_varius": "short flat bill about two-thirds of the head length; tail about 40% of total length; slim body; "
    "short legs.",
    "Chlorophonia_cyanocephala": "stubby bill about half the head length; short tail, about 25% of total length; compact small "
    "body; short legs.",
}

# The pose every sticker is drawn in (GUIDELINES.md section 4), unless a species gives its own "pose".
# Birds are perched on a faint twig by default; "perch": "wire" marks swallows and martins, "perch": "ground"
# the birds that live on the ground.
POSE = ("head toward the left of the frame, side view, camera at the bird's eye level, body turned slightly toward "
        "the viewer; {stance}; wings folded; bill closed.")
# How a perch is drawn (GUIDELINES.md section 4): faint, like the pale pencil-and-wash branches of old plates.
PERCHES = {
    "twig": "a thin, natural twig, as real as in a fine natural-history plate: slightly irregular and gently curved, with "
    "a few small nodes and fine bark texture, soft shading so it reads as round, in a muted pale grey-brown, drawn with "
    "a lighter, softer touch than the bird so it stays secondary, but clearly a real twig, not a flat line or a "
    "stick. No leaves (at most one tiny bud). It is short: it reaches only a little past the feet, about half the "
    "length of the bird's head on each side, and ends in a natural thin or broken tip. No thick branch, no shadow",
    "wire": "a single thin, straight wire drawn faintly in pale grey, slightly slanted; it is short, as short as a "
    "twig: it reaches only a little past the feet, about half the length of the bird's head on each side, never as "
    "far as the tail tip, and fades out at both ends; no post, no shadow",
}
# Both feet hold the perch: the commonest fault of a drawn perch is toes and claws left hanging in the air.
GRIP = ("It passes through both feet, and every toe of both feet wraps round it: the front toes curl over the top and "
        "down its near side, the hind toe grips it from behind, the claws close round it. No toe or claw hangs in the "
        "air, and no gap between the feet and the perch")
STANCES = {
    "twig": "perched upright on " + PERCHES["twig"] + ". " + GRIP + "; the body sits over the feet",
    "wire": "sitting low on " + PERCHES["wire"] + ". " + GRIP,
    "ground": "standing upright on flat ground, both feet flat with the toes spread out; the ground itself is NOT "
    "drawn, the background is flat grey right up to the toes",
    "water": "swimming on calm water, seen from the side: the lower part of the body is hidden below a straight, level "
    "waterline, so the bird's outline ends in that clean horizontal line; the water itself is NOT drawn, the "
    "background is flat grey right up to the waterline",
}
# Birds drawn in flight (swifts, frigatebirds, a few kites) share this pose unless they give their own.
FLIGHT_POSE = ("in flight, seen from below and a little to the side, the body horizontal with the head toward the left "
               "of the frame; both wings spread to the sides, one toward the top of the frame and one toward the "
               "bottom, mirroring each other across the body and both swept back as in life, never one wing forward "
               "past the head; feet tucked in, not visible; bill closed.")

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
    # Rio Grande do Sul observations, most-faved first.
    "Pitangus_sulphuratus": [146371155, 140935576, 330035232, 60891617],
    "Turdus_rufiventris": [118712064, 309261738, 328821717, 355747870],
    "Myiopsitta_monachus": [264745539, 65766105, 242768653, 79871468],
    "Thraupis_sayaca": [305129227, 141119984, 205308580, 82082301],
    "Tyrannus_melancholicus": [193711224, 291888718, 262805126, 37238952],
    "Troglodytes_musculus": [324226824, 238805349, 146503171, 73450349],
    "Brotogeris_chiriri": [42487630, 209737757, 100932637, 410572514],
    "Passer_domesticus": [143126624, 156659986, 103208143, 68591558],
    "Euphonia_chlorotica": [225977378, 330690784, 104198495, 64333589],
    "Setophaga_pitiayumi": [112579119, 110053725, 220805354, 308824110],
    "Turdus_amaurochalinus": [121522420, 145936115, 58293679, 139185825],
    "Cyclarhis_gujanensis": [333624288, 207700457, 333624295, 280084835],
    # Rio Grande do Sul observations, most-faved first.
    "Rauenia_bonariensis": [60843785, 120095084, 253772793, 152045002],
    "Chlorostilbon_lucidus": [123158865, 251818006, 260494031, 72472023],
    "Basileuterus_culicivorus": [125365074, 404868742, 311550770, 139185814],
    "Amazona_aestiva": [270252227, 247135236, 283503999, 59942105],
    "Tyrannus_savana": [327037769, 413246086, 413903759, 329621306],
    "Cranioleuca_obsoleta": [152719116, 207706042, 142751911, 258665622],
    "Elaenia_flavogaster": [364254357, 396479098, 210895402, 174594487],
    "Synallaxis_spixi": [311254175, 225489109, 410115063, 311254176],
    "Piaya_cayana": [161298600, 99901916, 282774482, 306893060],
    "Elaenia_parvirostris": [192487310, 111792434, 141114627, 138583475],
    "Thamnophilus_caerulescens": [301881387, 251970920, 81946181, 312544996],
    "Geothlypis_velata": [63537560, 171418051, 64674096, 144315720],
    "Progne_chalybea": [185741039, 319376817, 348397695, 197626542],
    "Certhiaxis_cinnamomeus": [262157205, 282732538, 49841717, 329204936],
    "Ortalis_squamata": [282774488, 201510563, 314782921, 38427955],
    "Microspingus_cabanisi": [364410385, 313541537, 312055805, 302692507],
    "Serpophaga_subcristata": [350020628, 339810666, 207487754, 20253914],
    "Chloroceryle_amazona": [354394278, 282534393, 254029440, 203756703],
    "Empidonomus_varius": [143221456, 65400129, 66147255, 260494017],
    "Chlorophonia_cyanocephala": [102003156, 258863009, 100161632, 211747322],
}

# The rest of the Aves de Porto Alegre birds live in bird-redraws.json, next to this script: each with path, name
# (Portuguese), en, sex, length, perch (twig, wire, ground, water or flight), marks, proportions and references.
FIXES = {
    "twig": "A true-to-life {en} perched on a twig, as in the reference photos; not bulkier than the real bird, not "
    "standing on the floor.",
    "wire": "A slim, true-to-life {en} sitting low on a wire, as in the reference photos; not bulkier than the real bird.",
    "ground": "A true-to-life {en} standing as it does in life, as in the reference photos; not bulkier than the real "
    "bird.",
    "water": "A true-to-life {en} swimming, as in the reference photos; not bulkier than the real bird.",
    "flight": "A true-to-life {en} in flight, as in the reference photos; both wings swept back and mirroring each other.",
}
SPECIES_FILE = HERE / "bird-redraws.json"
if SPECIES_FILE.exists():
    for _stem, _e in json.loads(SPECIES_FILE.read_text()).items():
        REDRAWS[_stem] = {k: _e[k] for k in ("path", "en", "sex", "length", "marks")}
        REDRAWS[_stem]["fix"] = _e.get("fix") or FIXES[_e["perch"]].format(en=_e["en"])
        if _e["perch"] == "flight":
            REDRAWS[_stem]["pose"] = _e.get("pose") or FLIGHT_POSE
        elif _e["perch"] != "twig":
            REDRAWS[_stem]["perch"] = _e["perch"]
        PROPORTIONS[_stem] = _e["proportions"]
        REFERENCES[_stem] = _e["references"]

GUIDELINES = OUT / "GUIDELINES.md"


def guideline_rules():
    """The 'Prompt rules' block of images/bird-stickers/GUIDELINES.md, sent with every generation."""
    text = GUIDELINES.read_text()
    m = re.search(r"<!-- prompt-rules:start -->\n(.*?)<!-- prompt-rules:end -->", text, re.S)
    if not m:
        sys.exit(f"No prompt-rules block in {GUIDELINES}")
    return m.group(1).strip()


PERCH_PROMPT = """Image 1 is a finished natural-history plate of one bird, a {en} ({sci}), on a flat light grey
#D9D9D9 background. Keep the bird exactly as it is: the same pose, position, size, plumage, colours, proportions
and feather detail; do not redraw, move, resize or restyle it. Only the toes and claws may change, as little as
needed to grip the perch. Keep the flat #D9D9D9 background everywhere else: no shadow, no texture, no frame, no
text.

Add the perch the bird is gripping: {perch}. {grip}."""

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


def generate(stem, round_no, corrections, add_perch_to=None):
    """Draw the bird from its reference board; or, with add_perch_to (an accepted image), add its faint perch."""
    s = {**REDRAWS[stem], "proportions": PROPORTIONS[stem]}
    sci = stem.replace("_", " ")
    if add_perch_to:
        prompt = PERCH_PROMPT.format(en=s["en"], sci=sci, perch=PERCHES[s.get("perch", "twig")], grip=GRIP)
        image = ("image[]", ("bird.png", pathlib.Path(add_perch_to).read_bytes(), "image/png"))
    else:
        pose = POSE.format(stance=STANCES[s.get("perch", "twig")])
        prompt = PROMPT.format(sci=sci, rules=guideline_rules(), **{"pose": pose, **s})
        image = ("image[]", ("board.jpg", board(stem), "image/jpeg"))
    if corrections:
        prompt += "\n\nCorrections (these win over anything above):\n" + "\n".join(f"- {c}" for c in corrections)
    folder = CACHE / stem
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"round{round_no}.prompt.txt").write_text(prompt)
    files = [image]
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
    # One piece: drop outlined islands not joined to the bird (a stretch of a faint perch past a gap in it).
    core = np.asarray(canvas.getchannel("A").point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MinFilter(15))) > 0
    if core.any():
        a = Image.fromarray((grow(core & (np.asarray(a) > 0), np.asarray(a) > 0) * 255).astype(np.uint8))
    outline = Image.new("RGBA", canvas.size, (255, 255, 255, 0))
    outline.putalpha(a.filter(ImageFilter.GaussianBlur(0.7)))
    out = OUT / REDRAWS[stem]["path"] / f"{stem}.webp"
    out.parent.mkdir(parents=True, exist_ok=True)
    sticker = Image.alpha_composite(outline, canvas)
    # Nothing past the white outline: the faded ends of a faint perch would otherwise poke out of the sticker.
    sticker.putalpha(ImageChops.multiply(sticker.getchannel("A"), outline.getchannel("A")))
    sticker.save(out, "WEBP", quality=88, method=6)
    return out


def latest_round(stem):
    """The newest generated image of a species: the one its sticker was finished from."""
    pngs = sorted((CACHE / stem).glob("round*.png"), key=lambda p: int(p.stem[5:]))
    if not pngs:
        sys.exit(f"{stem}: no generated image in {CACHE / stem}")
    return pngs[-1]


def bird_round(stem):
    """The newest image of the bird itself, before any perch was added: what --add-perch starts from."""
    pngs = sorted((CACHE / stem).glob("round*.png"), key=lambda p: int(p.stem[5:]), reverse=True)
    for png in pngs:
        if not png.with_suffix(".prompt.txt").read_text().startswith(PERCH_PROMPT[:40]):
            return png
    sys.exit(f"{stem}: no image of the bird without a perch")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("species", nargs="*", help="Genus_species (default: all in REDRAWS)")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--correction", action="append", default=[])
    ap.add_argument("--boards-only", action="store_true")
    ap.add_argument("--workers", type=int, default=4, help="images generated at once")
    ap.add_argument("--finish", help="cut out this generated image instead of generating")
    ap.add_argument("--add-perch", action="store_true",
                    help="add the perch to the bird's newest image without one (as the next round), keeping the bird")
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
        if a.add_perch:
            png = generate(stem, int(latest_round(stem).stem[5:]) + 1, a.correction, add_perch_to=bird_round(stem))
        else:
            png = generate(stem, a.round, a.correction)
        return f"{png.relative_to(ROOT)} -> {finish(png, stem).relative_to(ROOT)}"

    def safe(stem):
        try:
            return one(stem)
        except (Exception, SystemExit) as e:  # one bird failing must not stop a long batch
            return f"{stem}: FAILED {e}"

    with ThreadPoolExecutor(a.workers) as pool:
        for line in pool.map(safe, stems):
            print(line, flush=True)


if __name__ == "__main__":
    main()
