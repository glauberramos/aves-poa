#!/usr/bin/env python3
"""Before/after images for the redrawn bird stickers: each huashu-bird-sticker original next to its redraw.

Writes images/bird-stickers/before-after.jpg (every redraw in NOTES that exists, two per row) and
images/bird-stickers/before-after/<Genus_species>.jpg (one per species). Originals come from huashu-bird-sticker
at the commit the site pins, cached in .cache/bird-redraws/<Genus_species>/original.webp.

Usage: python3 scripts/bird-sticker-before-after.py [Genus_species ...]   (default: the first 50 redraws)
"""
import io
import pathlib
import sys

import requests
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name == "scripts" else HERE
STICKERS = ROOT / "images" / "bird-stickers"
CACHE = ROOT / ".cache" / "bird-redraws"
HUASHU = "https://cdn.jsdelivr.net/gh/alchaincyf/huashu-bird-sticker@c47e1d03c0255a28884cbb7bc01b57c8702465d9/stickers"

# Portuguese name and what changed (what was wrong -> what the redraw shows), in redraw order.
NOTES = {
    "Pyrocephalus_rubinus": ("príncipe", "round, oversized head → slim flycatcher"),
    "Chiroxiphia_caudata": ("tangará", "spherical, no streamers → oval body, 2 tail streamers"),
    "Coryphospingus_cucullatus": ("tico-tico-rei", "puffy, spiky crest → slim, crest flat"),
    "Poospiza_nigrorufa": ("quem-te-vestiu", "thrush-like bulk → slender warbling finch"),
    "Sporophila_caerulescens": ("coleirinho", "long, heavy → tiny compact seedeater"),
    "Camptostoma_obsoletum": ("risadinha", "fluffy chick → neat tyrannulet"),
    "Veniliornis_spilogaster": ("pica-pau-verde-carijó", "brown, thrush stance → olive, woodpecker stance"),
    "Cacicus_chrysopterus": ("tecelão", "yellowish eye, no yellow rump → blue eye, yellow rump"),
    "Coereba_flaveola": ("cambacica", "white crown, long sunbird bill → black crown, short bill"),
    "Vanellus_chilensis": ("quero-quero", "white crest → black crest"),
    "Pygochelidon_cyanoleuca": ("andorinha-pequena-de-casa", "chunky, big head → slim swallow"),
    "Chaetura_meridionalis": ("andorinhão-do-temporal", "bent wings, fanned tail → stiff sickle wings, short tail"),
    "Hylocharis_chrysura": ("beija-flor-dourado", "orange head → golden-green head, cinnamon chin"),
    "Progne_tapera": ("andorinha-do-campo", "puffed-up ball → slim martin"),
    "Colaptes_melanochloros": ("pica-pau-verde-barrado", "round, thrush stance → woodpecker stance"),
    "Colaptes_campestris": ("pica-pau-do-campo", "black throat (northern form) → white throat (RS form)"),
    "Icterus_pyrrhopterus": ("encontro", "patch mid-wing, crow bill → shoulder epaulet, fine bill"),
    "Turdus_leucomelas": ("sabiá-barranco", "brown head → grey head"),
    "Pitangus_sulphuratus": ("bem-te-vi", "on the floor, stilt legs → perched"),
    "Turdus_rufiventris": ("sabiá-laranjeira", "on the floor, stilt legs → perched"),
    "Myiopsitta_monachus": ("caturrita", "parrot on the floor → perched, two toes forward and two back"),
    "Thraupis_sayaca": ("sanhaço-cinzento", "on the floor, stilt legs → perched"),
    "Tyrannus_melancholicus": ("suiriri", "on the floor, stilt legs → perched upright"),
    "Troglodytes_musculus": ("corruíra", "on the floor, stilt legs → perched, tail cocked"),
    "Brotogeris_chiriri": ("periquito-de-encontro-amarelo", "parrot on the floor → perched"),
    "Passer_domesticus": ("pardal", "on the floor, stilt legs → perched"),
    "Euphonia_chlorotica": ("fim-fim", "on the floor, stilt legs → perched"),
    "Setophaga_pitiayumi": ("mariquita", "on the floor, stilt legs → perched"),
    "Turdus_amaurochalinus": ("sabiá-poca", "on the floor, stilt legs → perched, throat-only streaks"),
    "Cyclarhis_gujanensis": ("pitiguari", "heavy, on the floor → sleek, perched"),
    "Rauenia_bonariensis": ("sanhaço-papa-laranja", "on the floor → perched"),
    "Chlorostilbon_lucidus": ("besourinho-de-bico-vermelho", "hummingbird on the floor → perched"),
    "Basileuterus_culicivorus": ("pula-pula", "on the floor → perched"),
    "Amazona_aestiva": ("papagaio-verdadeiro", "parrot on the floor → perched"),
    "Tyrannus_savana": ("tesourinha", "on the floor → perched"),
    "Cranioleuca_obsoleta": ("arredio-oliváceo", "on the floor → perched"),
    "Elaenia_flavogaster": ("guaracava-de-barriga-amarela", "on the floor → perched"),
    "Synallaxis_spixi": ("joão-teneném", "on the floor → perched"),
    "Piaya_cayana": ("alma-de-gato", "on the floor → perched"),
    "Elaenia_parvirostris": ("tuque-pium", "on the floor → perched"),
    "Thamnophilus_caerulescens": ("choca-da-mata", "on the floor → perched"),
    "Geothlypis_velata": ("pia-cobra", "on the floor → perched"),
    "Progne_chalybea": ("andorinha-grande", "on the floor → on a wire"),
    "Certhiaxis_cinnamomeus": ("curutié", "on the floor → perched"),
    "Ortalis_squamata": ("aracuã-escamoso", "on the floor → perched"),
    "Microspingus_cabanisi": ("quete-do-sul", "on the floor → perched"),
    "Serpophaga_subcristata": ("alegrinho", "on the floor → perched"),
    "Chloroceryle_amazona": ("martim-pescador-verde", "on the floor → perched"),
    "Empidonomus_varius": ("peitica", "on the floor → perched"),
    "Chlorophonia_cyanocephala": ("gaturamo-rei", "on the floor → perched"),
}

# The other birds (scripts/bird-redraws.json) get an image only when named on the command line: a before/after
# for all 286 would add about 45 MB to the repository for little gain.
SHEET = list(NOTES)
_SPECIES = HERE / "bird-redraws.json"
if _SPECIES.exists():
    import json
    for _stem, _e in json.loads(_SPECIES.read_text()).items():
        NOTES.setdefault(_stem, (_e["name"].lower(), "huashu sticker → redrawn to GUIDELINES.md"))

FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
RED, GREEN, GREY, BORDER = (180, 40, 40), (30, 150, 100), (110, 110, 110), (205, 205, 205)


def font(size):
    try:
        return ImageFont.truetype(FONT, size)
    except OSError:
        return ImageFont.load_default()


def after_path(stem):
    found = list(STICKERS.glob(f"*/*/{stem}.webp"))
    return found[0] if found else None


def before(stem, after):
    cached = CACHE / stem / "original.webp"
    if not cached.exists():
        family = after.relative_to(STICKERS).parent.as_posix()
        r = requests.get(f"{HUASHU}/{family}/{stem}.webp", timeout=60, headers={"User-Agent": "bird-sticker-before-after"})
        r.raise_for_status()
        cached.parent.mkdir(parents=True, exist_ok=True)
        cached.write_bytes(r.content)
    return Image.open(cached).convert("RGBA")


def fit(im, box):
    im = im.copy()
    im.thumbnail(box, Image.LANCZOS)
    return im


def panel(stem, w, h, scale=1.0):
    """One species: before and after side by side on white, labels on top, names below."""
    pt, note = NOTES[stem]
    after = after_path(stem)
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    pad = round(10 * scale)
    top, bottom = round(40 * scale), round(95 * scale)
    half = (w - 3 * pad) // 2
    box = (half, h - top - bottom)
    for i, (label, colour, sticker) in enumerate([("before", RED, before(stem, after)),
                                                   ("after", GREEN, Image.open(after).convert("RGBA"))]):
        x = pad + i * (half + pad)
        d.text((x + pad, round(12 * scale)), label, fill=colour, font=font(round(19 * scale)))
        s = fit(sticker, box)
        img.paste(s, (x + (half - s.width) // 2, top + (box[1] - s.height) // 2), s)
    d.text((pad + 2, h - bottom + round(20 * scale)), f"{pt} · {stem.replace('_', ' ')}", fill="black", font=font(round(25 * scale)))
    d.text((pad + 2, h - bottom + round(55 * scale)), note, fill=GREY, font=font(round(18 * scale)))
    return img


def main():
    stems = [s for s in (sys.argv[1:] or SHEET) if after_path(s)]
    on_sheet = [s for s in stems if s in SHEET]
    missing = [s for s in (sys.argv[1:] or SHEET) if s not in stems]
    if missing:
        print("No redraw yet, skipped:", ", ".join(missing))
    if not stems:
        sys.exit("No redraws found.")
    out_dir = STICKERS / "before-after"
    out_dir.mkdir(parents=True, exist_ok=True)
    for stem in stems:
        panel(stem, 1520, 900, 1.6).save(out_dir / f"{stem}.jpg", quality=88)

    pw, ph, gap, head = 870, 495, 10, 50
    rows = (len(on_sheet) + 1) // 2
    sheet = Image.new("RGB", (2 * pw + 3 * gap, head + rows * (ph + gap) + gap), "white")
    d = ImageDraw.Draw(sheet)
    d.text((gap + 10, 14), "Original (huashu-bird-sticker)   vs   redraw (scientific-plate style per GUIDELINES.md, gpt-image-2.5-flare)",
           fill="black", font=font(24))
    for i, stem in enumerate(on_sheet):
        x, y = gap + (i % 2) * (pw + gap), head + (i // 2) * (ph + gap)
        sheet.paste(panel(stem, pw, ph), (x, y))
        d.rounded_rectangle((x, y, x + pw - 1, y + ph - 1), radius=8, outline=BORDER, width=2)
    sheet.save(STICKERS / "before-after.jpg", quality=86)
    print(f"{len(on_sheet)} species → {(STICKERS / 'before-after.jpg').relative_to(ROOT)}; {len(stems)} → before-after/<species>.jpg")


if __name__ == "__main__":
    main()
