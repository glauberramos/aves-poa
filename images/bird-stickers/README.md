# Redrawn bird stickers

Redraws of [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) stickers that came out
bulkier than the real bird (rounder bodies, bigger heads, a caricature look) or missed a field mark. Reviewed:
the Aves do Podocarpus list (COA-POA field trip, Nov 2026) and, in Dec 2026, the 50 commonest birds of the
Aves de Porto Alegre page (huashu data 2.3.15); 10 of those 50 were redrawn. The folders follow
huashu's layout (`<Order>/<Family>/<Genus_species>.webp`, 1,000 px on the long side, white outline), so a
file can stand in for the huashu sticker of the same name.

`before-after.jpg` shows every redraw next to its huashu original (at the commit the site pins, so a few
originals already look better than when they were first redrawn), and `before-after/<Genus_species>.jpg` has
one image per species. Rebuild both with `scripts/bird-sticker-before-after.py`.

| Species | What was wrong |
|---|---|
| príncipe, *Pyrocephalus rubinus* | round ball body, oversized head |
| tangará, *Chiroxiphia caudata* | spherical body, no long central tail feathers |
| tico-tico-rei, *Coryphospingus cucullatus* | puffed-up body, spiky raised crest |
| quem-te-vestiu, *Poospiza nigrorufa* | heavy, thrush-like body |
| coleirinho, *Sporophila caerulescens* | long, heavy body for a seedeater |
| risadinha, *Camptostoma obsoletum* | fluffy, chick-like ball |
| pica-pau-verde-carijó, *Veniliornis spilogaster* | brown, standing like a thrush |
| tecelão, *Cacicus chrysopterus* | yellowish eye, no yellow rump |
| cambacica, *Coereba flaveola* | white stripe on the crown, long sunbird bill |
| quero-quero, *Vanellus chilensis* | white crest (it's black) |
| andorinha-pequena-de-casa, *Pygochelidon cyanoleuca* | chunky body, big head |
| andorinhão-do-temporal, *Chaetura meridionalis* | bent wings and fanned tail, like a swallow |
| beija-flor-dourado, *Hylocharis chrysura* | orange-red head (it's golden-green, only the chin cinnamon) |
| andorinha-do-campo, *Progne tapera* | puffed-up round body |
| pica-pau-verde-barrado, *Colaptes melanochloros* | round body, standing like a thrush |
| pica-pau-do-campo, *Colaptes campestris* | black throat of the northern form; Rio Grande do Sul birds are white-throated |
| encontro, *Icterus pyrrhopterus* | chestnut patch mid-wing instead of the shoulder, crow-like bill |
| sabiá-barranco, *Turdus leucomelas* | brown head (it's grey) |

Made with `scripts/bird-sticker-redraw.py`: OpenAI gpt-image-2.5-flare (medium), from a written description
of each bird (field marks and measured proportions) and a board of four iNaturalist reference photos.
[`GUIDELINES.md`](GUIDELINES.md) sets the standard every sticker must meet: a realistic scientific-plate style,
true proportions, never bulkier than the real bird. The script sends its prompt rules with every generation,
and each result is checked against its review checklist. All 18 were redrawn to it in Dec 2026, replacing
earlier photographic-style redraws that stood on long, spindly legs. These are AI-generated illustrations, not
photographs, and were not checked by experts. They may have errors.

## Reference photos

Research-grade iNaturalist observations, chosen by hand. The photos were used only as references and
are not part of the stickers.

- *Pyrocephalus rubinus*: Mike Stewart (CC BY-NC), Franco montaño (CC BY-NC), David F. Belmonte (CC BY), Jorge Herreros de Lartundo (CC BY)
- *Chiroxiphia caudata*: drbrachydactyl (CC BY-NC), Lindolfo Souto (CC BY), David F. Belmonte (CC BY), Manequinho Correia (CC BY-NC)
- *Coryphospingus cucullatus*: Valeria Vieira (CC BY-NC), Patrícia Nicoloso (CC BY-NC), Jonathan Lorencetti Ehlert (CC BY-SA), Sebastián Lescano (CC BY-NC)
- *Poospiza nigrorufa*: Gonzalo González Mora (CC BY), David F. Belmonte (CC BY), Pablo Edgardo Lucconi Grisolia (CC BY-NC), gustarocca1976 (CC BY-NC)
- *Sporophila caerulescens*: Adrian Antunez (CC BY-NC), Adriana Machado (CC BY), Gustavo Fernando Durán (CC BY-NC-SA), graciela_gplp (CC BY-NC)
- *Camptostoma obsoletum*: Nil Rodrigues (CC BY-NC), Diego Trillo (CC BY-NC), Michelle Delaloye (CC BY-NC), Diego Caballero (CC BY-NC)
- *Veniliornis spilogaster*: Guillermo Menéndez (CC BY-NC, two photos), two CC0 photos
- *Cacicus chrysopterus*: melinacuello (CC BY-NC), Gabriel Delasala (CC BY-NC), Tomás Aguirre Vallés (CC BY-NC), one CC0 photo
- *Coereba flaveola*: Gabriel Martínez (CC BY), Esteban Poveda (CC BY), Edison Díaz (CC BY-NC-SA), Luis Guillermo (CC BY-NC)
- *Vanellus chilensis*: joakosbirdlife (CC BY-NC), carolinasosa (CC BY-NC), DANIEL OSCAR MOLINA (CC BY-NC), Allen Chartier (CC BY-NC)
- *Pygochelidon cyanoleuca*: Esteban Poveda (CC BY), Bruce Taylor (CC BY-NC), Steve Foss (CC BY-NC), Rocio Reybal (CC BY-NC)
- *Chaetura meridionalis*: chrisfarias (CC BY-NC), Don Marsille (CC BY-NC), fabricio_reis_costa (CC BY-NC), Ad Konings (CC BY-NC)
- *Hylocharis chrysura*: Gustavo Fernando Durán (CC BY-NC-SA), Tomás Molina Ehrman (CC BY-NC), Adrian Braidotti (CC BY-NC), Eduardo Luis Beltrocco (CC BY)
- *Progne tapera*: Julieta Ameglio (CC BY-NC), Isabel Coradi Gomes (CC BY-NC), Paul Cools (CC BY-NC), Luciano Silveira (CC BY-SA)
- *Colaptes melanochloros*: eduardovieira17 (CC BY-NC, two photos), Juani (CC BY-NC), Ad Konings (CC BY-NC)
- *Colaptes campestris* (all from Rio Grande do Sul): Daniel Dias (CC BY-SA, two photos), katiaclick (CC BY-NC), one CC0 photo
- *Icterus pyrrhopterus*: KENNEDY BORGES (CC BY-NC), Iván Eroles (CC BY-NC), Victoria (CC BY-NC), Rodrigo Paiva Lázaro (CC BY)
- *Turdus leucomelas*: Victor Hugo Rebecchi Siqueira (CC BY-NC), Ad Konings (CC BY-NC), Marc Henrion (CC BY-NC), Arthur Bruck (CC BY)

The observation IDs are in `REFERENCES` in the script.
