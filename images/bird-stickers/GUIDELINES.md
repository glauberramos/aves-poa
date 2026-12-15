# Bird sticker guidelines

What a good bird sticker looks like, and how to check one. `scripts/bird-sticker-redraw.py` reads the
**Prompt rules** section at the end of this file and sends it with every generation, so edit the rules
here, not in the script.

## Goal

A sticker should be accurate enough to identify the species from it alone. Picture a plate from a
classic natural-history book: a bird painted from specimens by someone who knew it, every proportion
measured, every feather tract in its place. It is not a cute icon, a mascot or a cartoon.

## 1. Style: a scientific plate

- **Look:** realistic, like the hand-painted plates in 19th- and early 20th-century ornithological
  monographs (Keulemans, Gould's lithographs, Fuertes) and the best modern field-guide plates.
- **Technique:** fine, precise brushwork in watercolour and gouache. Individual feathers read as
  feathers: scapulars, wing coverts, tertials and primaries are each drawn as their own rows.
- **Light and colour:** soft, even light from the upper left. Colours are true to life, not boosted or
  neon, and gloss and iridescence are shown as they really look.
- **Never:**
  - cartoon or chibi shapes, big shiny "cute" eyes, outlines drawn around the bird, flat vector fills
    or 3D-render plastic skin
  - the fake shallow focus or rim light of a photo
- **Background:** none. The bird is painted alone on flat #D9D9D9 grey, which the pipeline cuts out.
  No paper texture, aged paper, vignette, shadow, branch, ground or caption.

## 2. Proportions: true to the real bird

The most common failure of AI bird drawings is wrong proportions, so check each item against the
species' measurements and the reference photos.

- **Total length** is bill tip to tail tip. Draw the bird so its parts fit the length given for the
  species.
- **Head:** in proportion to the body. A small passerine's head is about a quarter to a third of the
  length from bill base to tail base; never larger. No baby-like big heads.
- **Bill:** length, depth and curve as in the species, measured against the head (for example "about
  as long as the head" or "half the head"). Seedeater bills are deep and short, flycatcher bills flat
  and thin, woodpecker bills straight chisels.
- **Tail:** its length as a share of total length, its shape (square, rounded, forked, graduated,
  stiff) and how far the folded wing tips reach along it (the primary projection).
- **Legs:**
  - In a perched songbird most of the leg is hidden in the belly feathers. The visible tarsus is short,
    usually no longer than the bill.
  - Swallows, martins and hummingbirds show almost no leg.
  - Only waders, lapwings and ground birds show long legs.
  - Long, spindly, stilt-like legs on a songbird are an error.
- **Feet:** the right toe arrangement. Woodpeckers have two toes forward and two back; songbirds have
  three forward and one back.
- **Eye:** natural size and placement for the species. Never enlarged.

## 3. Bulk: never heavier than the real bird

- **Shape:** sleek, with the feathers lying flat as in an alert bird in mild weather. Not fluffed up
  against the cold, not a ball, not a pear.
- **Body:** about as deep as the reference photos show. A swallow, a flycatcher or a warbling finch is
  slim; only species that really are plump (a seedeater, a manakin) may look compact. When in doubt,
  draw it slimmer.
- **Neck and chest:** visible where the species shows them. The head is not sunk into a round body.

## 4. Pose

- **View:** side view, head toward the left, camera at the bird's eye level, body turned slightly
  toward the viewer. Wings folded and bill closed.
- **Perching:** perched upright as on an invisible horizontal line, both feet gripping it, and the pose
  natural for the species:
  - a woodpecker sits upright with its stiff tail pressed down as a prop
  - a lapwing or flicker stands on the ground line
  - a swallow sits low on a wire
- **Exceptions:** a species that is almost never seen perched (a swift) is drawn in flight. Its own
  `pose` in `REDRAWS` replaces this one.

## 5. Plumage and field marks

- **Which plumage:** draw the plumage named in `REDRAWS` (adult male, adult, …). Where a species
  varies by region, draw the form found in Rio Grande do Sul. An example is the white-throated Campo
  Flicker.
- **Field marks:** every one listed for the species must be visible, in the right place and colour.
  - A mark on the crown is not the same as a mark over the eye.
  - A shoulder patch is at the bend of the wing, not in the middle of it.
- **Nothing extra:** do not add marks the species does not have, such as streaks, wing bars, eye-rings
  or crests that the reference photos don't show.

## 6. Technical

- **Canvas:** 1536 × 1024. One bird, complete and centred, with bill, feet and tail tip inside the
  frame.
- **Cut-out:** the flat #D9D9D9 grey is cut away and a white outline added (about 11 px at 1,000 px).
  The sticker is saved as WebP, 1,000 px on the long side.
- **References:** each species has a 2×2 board of four research-grade, CC-licensed iNaturalist
  photos. The photos show a clear side view of the plumage being drawn. Credits go in `README.md`.

## 7. Review checklist

Compare every result with its reference board before keeping it. Redo it with a correction if any of
these fails:

1. Does it look like a painted scientific plate, and not like a cartoon, a 3D render or a photo?
2. Is the head no larger than in the photos?
3. Do the bill length, depth and curve match the photos?
4. Do the tail length and shape, and how far the wing tips reach, match the photos?
5. Is the body no deeper or rounder than in the photos?
6. Are the legs the right length (short on songbirds), with the right toes?
7. Are all the field marks there, in the right place, with no extra ones?
8. Is the pose natural for the species?
9. Is the cut-out clean, with no grey fringe, no lost bill or feet, and no specks?

## Prompt rules

The script sends the text between the two markers word for word, followed by the species' own
description: its size, field marks, proportions and corrections.

<!-- prompt-rules:start -->
Style: a realistic scientific natural-history plate. Hand-painted watercolour and gouache with fine,
precise brushwork, in the tradition of 19th- and early 20th-century ornithological monographs and the
best modern field-guide plates. Every feather tract is drawn as its own rows of feathers, colours are
true to life, and the light is soft and even from the upper left. It is not a photograph, not a 3D render,
not a cartoon, not cute: no outline around the bird, no flat vector fills, no enlarged eyes, no
exaggerated shapes.

Proportions must be true to the real bird, measured against the stated size and the reference photos:
head size, bill length, depth and curve relative to the head, tail length and shape, how far the folded
wing tips reach along the tail, leg length and toe arrangement. On a perched songbird most of the leg is
hidden in the belly feathers and the visible tarsus is short, no longer than the bill; no long, spindly
legs. The eye is natural size.

Never bulkier than the real bird: sleek feathers lying flat, as in an alert bird in mild weather; not
fluffed up, not a ball or a pear shape, no oversized head, no head sunk into the body. When in doubt,
slimmer.

Background: flat uniform light grey #D9D9D9 with no paper texture, no aged paper, no vignette, no shadow,
no branch, ground, text, labels, insets or comparison panels. No white outline or sticker border.
<!-- prompt-rules:end -->
