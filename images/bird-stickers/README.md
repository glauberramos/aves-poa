# Redrawn bird stickers

Redraws of [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) stickers that came out
bulkier than the real bird (rounder bodies, bigger heads, a caricature look) or missed a field mark. Reviewed:
the Aves do Podocarpus list (COA-POA field trip, Nov 2026) and, in Dec 2026, the 50 commonest birds of the
Aves de Porto Alegre page (huashu data 2.3.15); 10 of those 50 were redrawn. Then, once
[`GUIDELINES.md`](GUIDELINES.md) asked for birds drawn where they live, the 12 commonest whose sticker stood flat
on the floor on stilt legs, though they live perched; then the next 20 such birds, for 50 redraws in all. The other 236 birds of
the page followed in Dec 2026, so every bird on the page now has a redraw. Their descriptions and reference
photos are in `scripts/bird-redraws.json`, and they're listed at the end of this file. The folders follow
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
| bem-te-vi, *Pitangus sulphuratus* | standing on the floor on stilt legs |
| sabiá-laranjeira, *Turdus rufiventris* | standing on the floor on stilt legs |
| caturrita, *Myiopsitta monachus* | a parrot standing on the floor |
| sanhaço-cinzento, *Thraupis sayaca* | standing on the floor on stilt legs |
| suiriri, *Tyrannus melancholicus* | standing on the floor on stilt legs |
| corruíra, *Troglodytes musculus* | standing on the floor on stilt legs |
| periquito-de-encontro-amarelo, *Brotogeris chiriri* | a parrot standing on the floor |
| pardal, *Passer domesticus* | standing on the floor on stilt legs |
| fim-fim, *Euphonia chlorotica* | standing on the floor on stilt legs |
| mariquita, *Setophaga pitiayumi* | standing on the floor on stilt legs |
| sabiá-poca, *Turdus amaurochalinus* | standing on the floor on stilt legs |
| pitiguari, *Cyclarhis gujanensis* | heavy body, standing on the floor |
| sanhaço-papa-laranja, *Rauenia bonariensis* | a tree or bush bird standing on the floor |
| besourinho-de-bico-vermelho, *Chlorostilbon lucidus* | a hummingbird standing on the floor |
| pula-pula, *Basileuterus culicivorus* | a tree or bush bird standing on the floor |
| papagaio-verdadeiro, *Amazona aestiva* | a parrot standing on the floor |
| tesourinha, *Tyrannus savana* | a tree or bush bird standing on the floor |
| arredio-oliváceo, *Cranioleuca obsoleta* | a tree or bush bird standing on the floor |
| guaracava-de-barriga-amarela, *Elaenia flavogaster* | a tree or bush bird standing on the floor |
| joão-teneném, *Synallaxis spixi* | a tree or bush bird standing on the floor |
| alma-de-gato, *Piaya cayana* | a tree or bush bird standing on the floor |
| tuque-pium, *Elaenia parvirostris* | a tree or bush bird standing on the floor |
| choca-da-mata, *Thamnophilus caerulescens* | a tree or bush bird standing on the floor |
| pia-cobra, *Geothlypis velata* | a tree or bush bird standing on the floor |
| andorinha-grande, *Progne chalybea* | a tree or bush bird standing on the floor |
| curutié, *Certhiaxis cinnamomeus* | a tree or bush bird standing on the floor |
| aracuã-escamoso, *Ortalis squamata* | a tree or bush bird standing on the floor |
| quete-do-sul, *Microspingus cabanisi* | a tree or bush bird standing on the floor |
| alegrinho, *Serpophaga subcristata* | a tree or bush bird standing on the floor |
| martim-pescador-verde, *Chloroceryle amazona* | a tree or bush bird standing on the floor |
| peitica, *Empidonomus varius* | a tree or bush bird standing on the floor |
| gaturamo-rei, *Chlorophonia cyanocephala* | a tree or bush bird standing on the floor |

Made with `scripts/bird-sticker-redraw.py`: OpenAI gpt-image-2.5-flare (medium), from a written description of
each bird (field marks and measured proportions) and a board of four iNaturalist reference photos.
[`GUIDELINES.md`](GUIDELINES.md) sets the standard every sticker must meet: a realistic scientific-plate
style, true proportions, never bulkier than the real bird. The script sends its prompt rules with every
generation, and each result is checked against its review checklist. Every redraw here follows it (the first
18 were redrawn to it in Dec 2026, replacing earlier photographic-style redraws that stood on long, spindly
legs). Perched birds hold a short, realistic, leafless twig, paler than the bird as on old plates, or a short
faint wire for the swallows and martins. It was added to each accepted drawing with `--add-perch`, an edit
that keeps the bird and adds only the perch. These are AI-generated illustrations, not photographs, and were
not checked by experts. They may have errors.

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

The 12 added for the floor-or-perch rule use Rio Grande do Sul photos:

- *Pitangus sulphuratus*: Patrícia Nicoloso (CC BY-NC, three photos), one CC0 photo
- *Turdus rufiventris*: Patrícia Nicoloso (CC BY-NC, three photos), Luciano Silveira (CC BY-SA)
- *Myiopsitta monachus*: Luciano Silveira (CC BY-SA), Adriano Luiz de Faria (CC BY-NC), Patrícia Nicoloso (CC BY-NC), one CC0 photo
- *Thraupis sayaca*: Luciano Silveira (CC BY-SA), Patrícia Nicoloso (CC BY-NC, two photos), katiaclick (CC BY-NC)
- *Tyrannus melancholicus*: kgigs (CC BY-NC), jefferson_silva (CC BY-NC), amazon-san (CC BY-NC), one CC0 photo
- *Troglodytes musculus*: Patrícia Nicoloso (CC BY-NC, two photos), two CC0 photos
- *Brotogeris chiriri*: Jeff Harding (CC BY-NC), inesavasconcelos (CC BY-NC), James Rawson (CC BY-NC), one CC0 photo
- *Passer domesticus*: Patrícia Nicoloso (CC BY-NC, two photos), Daniel Dias (CC BY-SA), Rodrigo BD (CC BY-NC)
- *Euphonia chlorotica*: fernandohofmann (CC BY-NC), h0pliaz (CC BY-NC), Ingrid Schumann Sessegolo (CC BY-NC-SA), Cassio Vargas (CC BY-NC)
- *Setophaga pitiayumi*: Daniel Dias (CC BY-SA), Ronaldo Garcia (CC BY-NC), Helena Ody Neves (CC BY-NC), one CC0 photo
- *Turdus amaurochalinus*: Patrícia Nicoloso (CC BY-NC, three photos), ginabellagamba (CC BY-NC)
- *Cyclarhis gujanensis*: amandapmarcon (CC BY-NC, two photos), Guilherme Cameis Freda (CC BY-SA), Renan Martini (CC BY-NC)

The next 20, also from Rio Grande do Sul photos:

- *Rauenia bonariensis*: Luiza L Mallmann (CC BY-NC), Patrícia Nicoloso (CC BY-NC), Daniel Dias (CC BY-SA), Ivo Carlos Zecchin (CC BY-NC)
- *Chlorostilbon lucidus*: Patrícia Nicoloso (CC BY-NC), Jhonny Tavares (CC BY-NC), Luciano Silveira (CC BY-SA), Rodrigo BD (CC BY-NC)
- *Basileuterus culicivorus* (all from Rio Grande do Sul): PampaSorro (CC BY), amandapmarcon (CC BY-NC), ginabellagamba (CC BY-NC), one CC0 photo
- *Amazona aestiva*: Gabriella (CC BY-NC), Tom Riggle (CC BY-SA), Guillermo Andreo (CC BY-NC), Jonas Rosoni (CC BY-NC)
- *Tyrannus savana*: PampaSorro (CC BY), Luciano Silveira (CC BY-SA), two CC0 photos
- *Cranioleuca obsoleta*: Manequinho Correia (CC BY-NC), Guilherme Cameis Freda (CC BY-SA), vinicius_s_domingues (CC BY), Guillermo Andreo (CC BY-NC)
- *Elaenia flavogaster*: Marcelo Okamoto (CC BY-NC), PampaSorro (CC BY), inesavasconcelos (CC BY-NC), one CC0 photo
- *Synallaxis spixi*: amandapmarcon (CC BY-NC, two photos), fernandohofmann (CC BY-NC), nataliagoulart (CC BY-NC)
- *Piaya cayana* (all from Rio Grande do Sul): inesavasconcelos (CC BY-NC), jefferson_silva (CC BY-NC), EDISON BORGES (CC BY-NC), one CC0 photo
- *Elaenia parvirostris*: inesavasconcelos (CC BY-NC), Guillermo Andreo (CC BY-NC, two photos), ginabellagamba (CC BY-NC)
- *Thamnophilus caerulescens*: fernandohofmann (CC BY-NC), Jhonny Tavares (CC BY-NC), Néri Andrades (CC BY-NC), amandapmarcon (CC BY-NC)
- *Geothlypis velata*: Carlos Eduardo Agne (CC BY-NC), jairo ortiz (CC BY-NC), Daniel Dias (CC BY-SA), one CC0 photo
- *Progne chalybea*: luiz_pattuzzo (CC BY-NC), Guillermo Andreo (CC BY-NC), two CC0 photos
- *Certhiaxis cinnamomeus*: Valeria Vieira (CC BY-NC), jefferson_silva (CC BY-NC), two CC0 photos
- *Ortalis squamata*: jefferson_silva (CC BY-NC), Carmen LM Tavares (CC BY-NC), inesavasconcelos (CC BY-NC), filipeidalgo (CC BY-NC)
- *Microspingus cabanisi*: jefferson_silva (CC BY-NC), amandapmarcon (CC BY-NC), Renan Martini (CC BY-NC, two photos)
- *Serpophaga subcristata*: Marcelo Okamoto (CC BY-NC), Guilherme Cameis Freda (CC BY-SA), marcelo_allende (CC BY-NC), one CC0 photo
- *Chloroceryle amazona*: jefferson_silva (CC BY-NC, two photos), Valeria Vieira (CC BY-NC), Viviane (CC BY-NC)
- *Empidonomus varius*: vinicius_s_domingues (CC BY), Néri Andrades (CC BY-NC, two photos), Luciano Silveira (CC BY-SA)
- *Chlorophonia cyanocephala*: Valeria Vieira (CC BY-NC), inesavasconcelos (CC BY-NC), two CC0 photos

## The other 236 birds

Redrawn to the guidelines in Dec 2026 from four research-grade iNaturalist photos each, picked automatically
(most-faved first, from Rio Grande do Sul where there were enough, then Brazil, then anywhere). Reference photos:

- João-de-Barro, *Furnarius rufus*: Luciano Silveira (CC BY-SA, four photos)
- Avoante, *Zenaida auriculata*: Patrícia Nicoloso (CC BY-NC, four photos)
- Pombo-doméstico, *Columba livia*: vinicius_s_domingues (CC BY), Henry S (CC BY-NC), Julia R. Kömmling (CC BY-NC), naoiwave (CC BY-NC)
- Tapicuru, *Phimosus infuscatus*: lucasmt (CC BY-NC), Natália Krieser (CC BY-NC), Leandro Peres (CC BY-NC), Luciano Silveira (CC BY-SA)
- Urubu-preto, *Coragyps atratus*: adrianabarros (CC BY-NC), Bruno Grassi (CC BY-NC), Patrícia Nicoloso (CC BY-NC), one CC0 photo
- Canário-da-terra, *Sicalis flaveola*: Patrícia Nicoloso (CC BY-NC, three photos), Luciano Silveira (CC BY-SA)
- Anu-branco, *Guira guira*: Patrícia Nicoloso (CC BY-NC), Jeff Harding (CC BY-NC), Martin Klippel (CC BY-NC), one CC0 photo
- Chupim, *Molothrus bonariensis*: Patrícia Nicoloso (CC BY-NC, two photos), amandapmarcon (CC BY-NC), Néri Andrades (CC BY-NC)
- Rolinha-roxa, *Columbina talpacoti*: Patrícia Nicoloso (CC BY-NC), Néri Andrades (CC BY-NC, two photos), amandapmarcon (CC BY-NC)
- Pomba-asa-branca, *Patagioenas picazuro*: James Rawson (CC BY-NC), Valeria Vieira (CC BY-NC), roberto_c_richard (CC BY-NC), one CC0 photo
- Carcará, *Caracara plancus*: Daniel Dias (CC BY-SA), Luciano Silveira (CC BY-SA), Michel Pick (CC BY), one CC0 photo
- Tico-tico, *Zonotrichia capensis*: Luciano Silveira (CC BY-SA, two photos), Carmen LM Tavares (CC BY-NC), henricansi (CC BY-NC)
- Quiriquiri, *Falco sparverius*: ginabellagamba (CC BY-NC), Helena Antonello (CC BY-NC), Helena Ody Neves (CC BY-NC), one CC0 photo
- Garça-branca-grande, *Ardea alba*: Luciano Silveira (CC BY-SA, two photos), Patrícia Nicoloso (CC BY-NC), Cristine D. Huff (CC BY-NC)
- Saracura-do-mato, *Aramides saracura*: Luciano Silveira (CC BY-SA), kgigs (CC BY-NC), abelardomendesjr (CC BY-NC), Milton Mendonça, Jr. (CC BY-NC)
- Asa-de-telha, *Agelaioides badius*: Luciano Silveira (CC BY-SA, two photos), Patrícia Nicoloso (CC BY-NC), jbio (CC BY-NC)
- Caraúna, *Plegadis chihi*: André Nogueira Thomas (CC BY), amandapmarcon (CC BY-NC), Danielly Cortes (CC BY-NC), abelardomendesjr (CC BY-NC)
- Juriti-pupu, *Leptotila verreauxi*: inesavasconcelos (CC BY-NC), Lorella (CC BY-SA), Guillermo Andreo (CC BY-NC), Miguel (CC BY-SA)
- Gavião-carijó, *Rupornis magnirostris*: Jonathan Lorencetti Ehlert (CC BY-SA), Luciano Silveira (CC BY-SA), Diogo (CC BY-NC), one CC0 photo
- Pula-pula-assobiador, *Myiothlypis leucoblephara*: Felipe Kenzo Aoyagui (CC BY-NC), pedrosantoss (CC BY-NC), Guillermo Menéndez (CC BY-NC), Valeria Vieira (CC BY-NC)
- Biguá, *Nannopterum brasilianum*: Leandro Peres (CC BY-NC), Luciano Silveira (CC BY-SA, two photos), amandapmarcon (CC BY-NC)
- Socó-dorminhoco, *Nycticorax nycticorax*: Patrícia Nicoloso (CC BY-NC), marilindner (CC BY-NC), PampaSorro (CC BY), Claudia Barros (CC BY-NC)
- Gavião-carrapateiro, *Daptrius chimachima*: Néri Andrades (CC BY-NC), Renan Martini (CC BY-NC), roberto_c_richard (CC BY-NC), amandapmarcon (CC BY-NC)
- Jaçanã, *Jacana jacana*: Luciano Silveira (CC BY-SA, two photos), Leandro Peres (CC BY-NC), Patrícia Nicoloso (CC BY-NC)
- Garça-branca-pequena, *Egretta thula*: Luciano Silveira (CC BY-SA, two photos), jefferson_silva (CC BY-NC), marilindner (CC BY-NC)
- Sabiá-do-campo, *Mimus saturninus*: Luciano Silveira (CC BY-SA), Carolina Caberlon (CC BY-NC), Patrícia Nicoloso (CC BY-NC), ayan_fleischmann (CC BY-NC)
- Galinha-d'água, *Gallinula galeata*: Luciano Silveira (CC BY-SA, two photos), Daniel Dias (CC BY-SA), one CC0 photo
- Socozinho, *Butorides striata*: abelardomendesjr (CC BY-NC), Valeria Vieira (CC BY-NC), Patrícia Nicoloso (CC BY-NC), amandapmarcon (CC BY-NC)
- Maria-faceira, *Syrigma sibilatrix*: Guilherme Cameis Freda (CC BY-SA), amandapmarcon (CC BY-NC, two photos), Carmen LM Tavares (CC BY-NC)
- Urubu-de-cabeça-vermelha, *Cathartes aura*: Luciano Silveira (CC BY-SA), Patrícia Nicoloso (CC BY-NC), Marcelo Okamoto (CC BY-NC), one CC0 photo
- Anu-preto, *Crotophaga ani*: Valeria Vieira (CC BY-NC), Patrícia Nicoloso (CC BY-NC, two photos), gabriel sibemberg (CC BY-NC)
- Rolinha-picuí, *Columbina picui* (all from Rio Grande do Sul): Patrícia Nicoloso (CC BY-NC, four photos)
- Bacurau-da-telha, *Systellura longirostris*: Guillermo Menéndez (CC BY-NC), Alonso Fuentes (CC BY), Damián Ganime (CC BY-NC), César Piñones Cañete (CC BY-NC)
- Garça-vaqueira, *Ardea ibis*: jefferson_silva (CC BY-NC), amandapmarcon (CC BY-NC, two photos), inesavasconcelos (CC BY-NC)
- Garibaldi, *Chrysomus ruficapillus*: Néri Andrades (CC BY-NC, two photos), amandapmarcon (CC BY-NC), Valeria Vieira (CC BY-NC)
- Suiriri-cavaleiro, *Machetornis rixosa*: Patrícia Nicoloso (CC BY-NC), Daniel Dias (CC BY-SA), Valeria Vieira (CC BY-NC), Guilherme Cameis Freda (CC BY-SA)
- Marreca-ananaí, *Amazonetta brasiliensis*: Michel Pick (CC BY), amandapmarcon (CC BY-NC, two photos), Néri Andrades (CC BY-NC)
- Tororó, *Poecilotriccus plumbeiceps*: Matheus Jacobsen (CC BY-NC), inesavasconcelos (CC BY-NC), Danielly Cortes (CC BY-NC), one CC0 photo
- Pi-puí, *Synallaxis cinerascens*: Bruno Luka de Souza Bambirra Silveira (CC BY), fernandohofmann (CC BY-NC), Rafa Weber Deprá (CC BY-NC), Maria Luzia Dobrovosky (CC BY-NC)
- Choca-de-chapéu-vermelho, *Thamnophilus ruficapillus* (all from Rio Grande do Sul): jefferson_silva (CC BY-NC), vinicius_s_domingues (CC BY), two CC0 photos
- Trepador-quiete, *Syndactyla rufosuperciliata*: Guilherme Cameis Freda (CC BY-SA), Daniel Dias (CC BY-SA), Maria Luzia Dobrovosky (CC BY-NC), Luis Vescia da Rosa (CC BY-NC)
- Tucão, *Elaenia sordida*: fernandohofmann (CC BY-NC), Guilherme Cameis Freda (CC BY-SA), two CC0 photos
- Borboletinha-do-mato, *Phylloscartes ventralis* (all from Rio Grande do Sul): Guillermo Andreo (CC BY-NC), Marcelo Okamoto (CC BY-NC), vinicius_s_domingues (CC BY), fernandohofmann (CC BY-NC)
- Bico-chato-de-orelha-preta, *Tolmomyias sulphurescens* (all from Rio Grande do Sul): fernandohofmann (CC BY-NC), PampaSorro (CC BY), Guilherme Cameis Freda (CC BY-SA), vinicius_s_domingues (CC BY)
- Cardeal, *Paroaria coronata*: Luiza L Mallmann (CC BY-NC), André Zani (CC BY-NC), abelardomendesjr (CC BY-NC), one CC0 photo
- Beija-flor-preto, *Florisuga fusca*: Charles Boufleur (CC BY-NC), Luiza L Mallmann (CC BY-NC), Guillermo Andreo (CC BY-NC), Valeria Vieira (CC BY-NC)
- Trinca-ferro, *Saltator similis*: PampaSorro (CC BY), Ingrid Schumann Sessegolo (CC BY-NC-SA), Patrícia Nicoloso (CC BY-NC), one CC0 photo
- Saracura-sanã, *Pardirallus nigricans*: amandapmarcon (CC BY-NC), Valeria Vieira (CC BY-NC), Omar Monzon Carmona (CC BY-NC), PampaSorro (CC BY)
- Bem-te-vi-rajado, *Myiodynastes maculatus*: Daniel Dias (CC BY-SA), fernandohofmann (CC BY-NC), amandapmarcon (CC BY-NC), Eduardo Tarnowski Siemionko (CC BY-NC)
- Sanã-parda, *Laterallus melanophaius*: amandapmarcon (CC BY-NC), Daniel Dias (CC BY-SA), PampaSorro (CC BY), Guillermo Andreo (CC BY-NC)
- Pica-pau-branco, *Melanerpes candidus*: amandapmarcon (CC BY-NC, two photos), fernandohofmann (CC BY-NC), Jonathan Lorencetti Ehlert (CC BY-SA)
- Martim-pescador-grande, *Megaceryle torquata*: Valeria Vieira (CC BY-NC), Jonathan Lorencetti Ehlert (CC BY-SA), Marcelo Okamoto (CC BY-NC), amandapmarcon (CC BY-NC)
- Garça-moura, *Ardea cocoi*: Cristine D. Huff (CC BY-NC), Luciano Silveira (CC BY-SA), bipugen (CC BY-NC), vinicius_s_domingues (CC BY)
- Saracura-três-potes, *Aramides cajaneus*: Victor Kenzo F. Tanaka (CC BY-NC), Guillermo Andreo (CC BY-NC), Jeff Harding (CC BY-NC), one CC0 photo
- Suiriri-pequeno, *Satrapa icterophrys*: Maria Luzia Dobrovosky (CC BY-NC), Guilherme Cameis Freda (CC BY-SA), PampaSorro (CC BY), one CC0 photo
- Tauató-miúdo, *Accipiter striatus*: Valeria Vieira (CC BY-NC, three photos), one CC0 photo
- Sabiá-coleira, *Turdus albicollis*: Valeria Vieira (CC BY-NC), Szymon Bzoma (CC BY-NC), two CC0 photos
- Carão, *Aramus guarauna*: Luciano Silveira (CC BY-SA, three photos), Leandro Peres (CC BY-NC)
- Trinta-réis-grande, *Phaetusa simplex*: Guillermo Andreo (CC BY-NC, two photos), Carmen LM Tavares (CC BY-NC), one CC0 photo
- Arapaçu-verde, *Sittasomus griseicapillus*: Renan Martini (CC BY-NC), Bruno Grassi (CC BY-NC), pedrosantoss (CC BY-NC), Valeria Vieira (CC BY-NC)
- Balança-rabo-de-máscara, *Polioptila dumicola*: Carlos Eduardo Agne (CC BY-NC), Valeria Vieira (CC BY-NC), amandapmarcon (CC BY-NC), paalves (CC BY-NC)
- Noivinha, *Xolmis irupero*: fernandohofmann (CC BY-NC), Valeria Vieira (CC BY-NC), Bianca Darski (CC BY-NC), one CC0 photo
- Gavião-de-cauda-curta, *Buteo brachyurus*: Juliana Hoppe (CC BY), Ingrid Schumann Sessegolo (CC BY-NC-SA), PampaSorro (CC BY), one CC0 photo
- Chupim-azeviche, *Molothrus rufoaxillaris*: Luciano Silveira (CC BY-SA), vinicius_s_domingues (CC BY, two photos), Guillermo Andreo (CC BY-NC)
- Andorinha-serradora, *Stelgidopteryx ruficollis*: Bruno Luka de Souza Bambirra Silveira (CC BY), Daniel Dias (CC BY-SA), two CC0 photos
- Ferro-velho, *Euphonia pectoralis*: fernandohofmann (CC BY-NC), Norton Santos (CC BY-NC), Bruno Oliani (CC BY-NC), one CC0 photo
- Chimango, *Daptrius chimango*: Luciano Silveira (CC BY-SA, three photos), one CC0 photo
- Saíra-preciosa, *Stilpnia preciosa*: Luca Lunardi (CC BY-NC), eduardovieira17 (CC BY-NC), Carmen LM Tavares (CC BY-NC), amandapmarcon (CC BY-NC)
- Narceja, *Gallinago paraguaiae*: jefferson_silva (CC BY-NC), three CC0 photos
- Andorinha-de-sobre-branco, *Tachycineta leucorrhoa*: Ronaldo Garcia (CC BY-NC), pedrosantoss (CC BY-NC), two CC0 photos
- Coruja-orelhuda, *Asio clamator*: Charles Boufleur (CC BY-NC), moniquecb (CC BY-NC), Luciano Silveira (CC BY-SA), one CC0 photo
- Tiziu, *Volatinia jacarina*: Valeria Vieira (CC BY-NC, two photos), amandapmarcon (CC BY-NC, two photos)
- Irré, *Myiarchus swainsoni*: amandapmarcon (CC BY-NC), Valeria Vieira (CC BY-NC), Guilherme Cameis Freda (CC BY-SA), andrebozz (CC BY-NC)
- Saíra-viúva, *Pipraeidea melanonota*: igor-santos (CC BY-NC), Valeria Vieira (CC BY-NC, two photos), one CC0 photo
- Tuque, *Elaenia mesoleuca*: Guillermo Andreo (CC BY-NC, two photos), Bruno Grassi (CC BY-NC), fernandohofmann (CC BY-NC)
- Tachã, *Chauna torquata*: Guilherme Cameis Freda (CC BY-SA), Luciano Silveira (CC BY-SA, two photos), one CC0 photo
- Coruja-buraqueira, *Athene cunicularia*: Luciano Silveira (CC BY-SA), Natalia (CC BY-NC), Daniel Dias (CC BY-SA), one CC0 photo
- Enferrujado, *Lathrotriccus euleri*: Danielly Cortes (CC BY-NC), Bruno Grassi (CC BY-NC), Guillermo Andreo (CC BY-NC), one CC0 photo
- Saci, *Tapera naevia*: Valeria Vieira (CC BY-NC), Guilherme Cameis Freda (CC BY-SA), jefferson_silva (CC BY-NC), Guillermo Andreo (CC BY-NC)
- Gavião-caboclo, *Buteogallus meridionalis*: Luciano Silveira (CC BY-SA, two photos), Rodrigo BD (CC BY-NC), one CC0 photo
- Martim-pescador-pequeno, *Chloroceryle americana*: amandapmarcon (CC BY-NC, three photos), inesavasconcelos (CC BY-NC)
- Socó-boi, *Tigrisoma lineatum*: Leandro Peres (CC BY-NC), Luciano Silveira (CC BY-SA), two CC0 photos
- Tiriba-de-testa-vermelha, *Pyrrhura frontalis*: antonio_dangelo (CC BY-NC), ayan_fleischmann (CC BY-NC, two photos), roberto_c_richard (CC BY-NC)
- Irerê, *Dendrocygna viduata*: Néri Andrades (CC BY-NC, three photos), Matheus Jacobsen (CC BY-NC)
- Bico-de-lacre, *Estrilda astrild*: Renan Martini (CC BY-NC), amandapmarcon (CC BY-NC), Nelson José Araujo (CC BY-NC), Daniel Dias (CC BY-SA)
- Tiê-preto, *Tachyphonus coronatus*: Carlos Eduardo Agne (CC BY-NC), Valeria Vieira (CC BY-NC, two photos), amandapmarcon (CC BY-NC)
- Beija-flor-de-topete-azul, *Stephanoxis loddigesii*: amandapmarcon (CC BY-NC, two photos), Rejane Z (CC BY-NC), one CC0 photo
- Maguari, *Ciconia maguari*: Daniel Dias (CC BY-SA), Luciano Silveira (CC BY-SA), Bruno Grassi (CC BY-NC), Marcio C Motta (CC BY-NC)
- Bichoita, *Schoeniophylax phryganophilus*: Brian Hofstetter (CC BY-NC), Daniel Dias (CC BY-SA), two CC0 photos
- Corujinha-do-mato, *Megascops choliba*: jefferson_silva (CC BY-NC), Charles Boufleur (CC BY-NC), Rafa Weber Deprá (CC BY-NC), one CC0 photo
- Tico-tico-do-campo, *Ammodramus humeralis*: Marcelo Okamoto (CC BY-NC), Valeria Vieira (CC BY-NC), two CC0 photos
- Caminheiro-zumbidor, *Anthus chii*: Guillermo Andreo (CC BY-NC), Néri Andrades (CC BY-NC, two photos), one CC0 photo
- Filipe, *Myiophobus fasciatus*: Valeria Vieira (CC BY-NC), fernandohofmann (CC BY-NC), Paulo Gonçalves Carvalho (CC BY-NC), amandapmarcon (CC BY-NC)
- Gavião-caramujeiro, *Rostrhamus sociabilis*: Manequinho Correia (CC BY-NC), Valeria Vieira (CC BY-NC), ayan_fleischmann (CC BY-NC), fernandohofmann (CC BY-NC)
- Juruviara, *Vireo chivi*: Marcelo Okamoto (CC BY-NC), roberto_c_richard (CC BY-NC), vanessabuchweitz (CC BY-NC), one CC0 photo
- Marreca-de-coleira, *Callonetta leucophrys*: kgigs (CC BY-NC), inesavasconcelos (CC BY-NC), Manequinho Correia (CC BY-NC), Carlos Eduardo Agne (CC BY-NC)
- Beija-flor-de-papo-branco, *Leucochloris albicollis*: Eridiane Lopes da Silva (CC BY-NC), Carlos Eduardo Agne (CC BY-NC), Carolina Caberlon (CC BY-NC), one CC0 photo
- Cardeal-do-banhado, *Amblyramphus holosericeus*: Lindolfo Souto (CC BY), inesavasconcelos (CC BY-NC), Carmen LM Tavares (CC BY-NC), one CC0 photo
- Neinei, *Megarynchus pitangua*: Rafa Weber Deprá (CC BY-NC), amandapmarcon (CC BY-NC), Bruno Grassi (CC BY-NC), one CC0 photo
- Saracura-do-banhado, *Pardirallus sanguinolentus*: vinicius_s_domingues (CC BY), Daniel Dias (CC BY-SA), Valeria Vieira (CC BY-NC), one CC0 photo
- Gaivota-maria-velha, *Chroicocephalus maculipennis*: jefferson_silva (CC BY-NC, two photos), Szymon Bzoma (CC BY-NC), Marcio C Motta (CC BY-NC)
- Saracuruçu, *Aramides ypecaha*: Guilherme Cameis Freda (CC BY-SA), Daniel Dias (CC BY-SA), fernandohofmann (CC BY-NC), one CC0 photo
- Inhambuguaçu, *Crypturellus obsoletus*: Guillermo Andreo (CC BY-NC, two photos), Eduardo Medina (CC BY-NC), amandapmarcon (CC BY-NC)
- Gaivota-de-cabeça-cinza, *Chroicocephalus cirrocephalus*: Luciano Silveira (CC BY-SA), Néri Andrades (CC BY-NC), fernandohofmann (CC BY-NC), KENNEDY BORGES (CC BY-NC)
- Gavião-do-banhado, *Circus buffoni*: Júlio Castellain (CC BY), Mauricio Silvera (CC BY-NC), Dana Aguilar (CC BY-NC), one CC0 photo
- Beija-flor-de-fronte-violeta, *Thalurania glaucopis*: guyincognito (CC BY-NC), Cristina Sininho Sa (CC BY), Valeria Vieira (CC BY-NC), Cicinho Martins (CC BY-NC)
- Juriti-de-testa-branca, *Leptotila rufaxilla*: fernandohofmann (CC BY-NC), Valeria Vieira (CC BY-NC), two CC0 photos
- Gaivotão, *Larus dominicanus*: Luciano Silveira (CC BY-SA, two photos), Bruno Luka de Souza Bambirra Silveira (CC BY), Néri Andrades (CC BY)
- Cavalaria, *Paroaria capitata*: José Carlos Merino Mombach (CC BY-NC), EDISON BORGES (CC BY-NC), Gabriela Adami Menegolla (CC BY-NC), jefferson_silva (CC BY-NC)
- Cabeça-seca, *Mycteria americana*: Néri Andrades (CC BY-NC), Marcio C Motta (CC BY-NC), Gervasio Silva Carvalho (CC BY-NC), vinicius_s_domingues (CC BY)
- Polícia-inglesa-do-sul, *Leistes superciliaris*: Valeria Vieira (CC BY-NC), amandapmarcon (CC BY-NC), two CC0 photos
- Chupa-dente, *Conopophaga lineata*: fernandohofmann (CC BY-NC), amandapmarcon (CC BY-NC), franco_mendez (CC BY-NC), one CC0 photo
- Sanhaço-do-coqueiro, *Thraupis palmarum*: amandapmarcon (CC BY-NC), Bruno Grassi (CC BY-NC), Guilherme Cameis Freda (CC BY-SA), Daniel Dias (CC BY-SA)
- Vira-folha, *Sclerurus scansor* (all from Rio Grande do Sul): fernandohofmann (CC BY-NC, two photos), Martin Klippel (CC BY-NC), Guillermo Andreo (CC BY-NC)
- João-pobre, *Serpophaga nigricans*: Valeria Vieira (CC BY-NC), Maria Luzia Dobrovosky (CC BY-NC), Luciano Patrón (CC BY-NC), luizanjos (CC BY-NC)
- Cochicho, *Anumbius annumbi*: Carmen LM Tavares (CC BY-NC), Bruno Luka de Souza Bambirra Silveira (CC BY), Valeria Vieira (CC BY-NC), Daniel Dias (CC BY-SA)
- Mocho-diabo, *Asio stygius*: RAFAEL (CC BY-NC), Martin Klippel (CC BY-NC), Marcelo Okamoto (CC BY-NC), jefferson_silva (CC BY-NC)
- Marreca-cricri, *Spatula versicolor*: Daniel Dias (CC BY-SA, two photos), Luciano Silveira (CC BY-SA), Bruno Linhares (CC BY-NC)
- Talha-mar, *Rynchops niger*: Daniel Dias (CC BY-SA), André Ambrozio (CC BY), PampaSorro (CC BY), thiagosilva-soares (CC BY-NC)
- Azulinho, *Cyanoloxia glaucocaerulea*: Valeria Vieira (CC BY-NC), Marcelo Okamoto (CC BY-NC), amandapmarcon (CC BY-NC), vinicius_s_domingues (CC BY)
- Chupim-do-brejo, *Pseudoleistes guirahuro*: Rodrigo BD (CC BY-NC), Guilherme Cameis Freda (CC BY-SA), two CC0 photos
- Sabiá-do-banhado, *Embernagra platensis*: Luciano Silveira (CC BY-SA, two photos), two CC0 photos
- Sanhaço-frade, *Stephanophorus diadematus*: antonioapr (CC BY-NC), Edson Luis Fabro Gasperin (CC BY-SA), Miguel P. Biasoli (CC BY-NC), dsk_raw (CC BY-NC)
- Saí-azul, *Dacnis cayana*: roberto_c_richard (CC BY-NC), moniquecb (CC BY-NC), Néri Andrades (CC BY-NC), one CC0 photo
- Taperuçu-de-coleira-branca, *Streptoprocne zonaris*: Paulo Gonçalves Carvalho (CC BY-NC), Guillermo Andreo (CC BY-NC, two photos), Valeria Vieira (CC BY-NC)
- João-porca, *Lochmias nematura*: amandapmarcon (CC BY-NC, two photos), Carlos Eduardo Agne (CC BY-NC), Danielly Cortes (CC BY-NC)
- Arapaçu-escamoso-do-sul, *Lepidocolaptes falcinellus*: fabio_sievers (CC BY-NC), Marcelo Okamoto (CC BY-NC), Carlos Eduardo Agne (CC BY-NC, two photos)
- Saí-andorinha, *Tersina viridis*: Jeff Harding (CC BY-NC), moniquecb (CC BY-NC), paalves (CC BY-NC), Valeria Vieira (CC BY-NC)
- Pica-pau-de-cabeça-amarela, *Celeus flavescens*: Mauricio Silvera (CC BY-NC), José Valério G. Escrig (CC BY-NC), alessandradalia (CC BY-SA), one CC0 photo
- Tipio, *Sicalis luteola*: Eduardo Franco (CC BY-NC), Volpe (CC BY-NC), José Vinícius de Medeiros (CC BY-NC-SA), Eric Carpenter (CC BY-NC)
- Sabiá-ferreiro, *Turdus subalaris*: laaira (CC BY-NC), fernandohofmann (CC BY-NC), two CC0 photos
- Bacurau-tesoura, *Hydropsalis torquata*: Valeria Vieira (CC BY-NC), amandapmarcon (CC BY-NC, two photos), Ivan Sazima (CC BY-NC)
- Pichororé, *Synallaxis ruficapilla*: yongestation (CC BY), Valeria Vieira (CC BY-NC), two CC0 photos
- Saíra-de-papo-preto, *Hemithraupis guira*: amandapmarcon (CC BY-NC), Valeria Vieira (CC BY-NC), Carlos Eduardo Agne (CC BY-NC), one CC0 photo
- Arapaçu-grande, *Dendrocolaptes platyrostris*: bipugen (CC BY-NC), jefferson_silva (CC BY-NC), Carla W. Mezzomo (CC BY-NC), fernandohofmann (CC BY-NC)
- Pica-pau-dourado, *Piculus aurulentus*: Valeria Vieira (CC BY-NC, two photos), Rafa Weber Deprá (CC BY-NC), Carlos Eduardo Agne (CC BY-NC)
- Urutau, *Nyctibius griseus*: PampaSorro (CC BY), Charles Boufleur (CC BY-NC), Renato dos Santos (CC BY-NC), one CC0 photo
- Suindara, *Tyto furcata*: Charles Boufleur (CC BY-NC), RAFAEL (CC BY-NC), amandapmarcon (CC BY-NC), demetriodeandrade (CC BY-NC)
- Marreca-caneleira, *Dendrocygna bicolor*: Charles Boufleur (CC BY-NC), caua_coimbra (CC BY-NC), Matheus Jacobsen (CC BY-NC), one CC0 photo
- Maria-preta-de-bico-azulado, *Knipolegus cyanirostris*: Valeria Vieira (CC BY-NC), Marcelo Okamoto (CC BY-NC), Pedro Sessegolo (CC BY-NC), one CC0 photo
- Caneleiro-verde, *Pachyramphus viridis*: Mauricio Rodrigo Schmitt (CC BY-NC), Valeria Vieira (CC BY-NC), Helio Lourencini (CC BY), Gabriel Leite (CC BY-NC)
- Jacurutu, *Bubo virginianus*: Jeff Skrentny (CC BY-NC), Michael Warner (CC BY), Sequoia Janirella Wrens (CC BY-NC), one CC0 photo
- Galinha-d'água-carijó, *Porphyriops melanops*: Nereston (Nelinho) Camargo (CC BY-NC), Daniel Dias (CC BY-SA), Valeria Vieira (CC BY-NC), Lindolfo Souto (CC BY)
- Caneleiro-preto, *Pachyramphus polychopterus*: bipugen (CC BY-NC), Valeria Vieira (CC BY-NC, two photos), Miguel A. Paixão (CC BY)
- Maçarico-solitário, *Tringa solitaria*: Luciano Silveira (CC BY-SA), Daniel Dias (CC BY-SA), Jorge Luiz dos Santos (CC BY-NC), amandapmarcon (CC BY-NC)
- Freirinha, *Arundinicola leucocephala*: amandapmarcon (CC BY-NC), Valeria Vieira (CC BY-NC, two photos), eduardovieira17 (CC BY-NC)
- Corujinha-do-sul, *Megascops sanctaecatarinae*: Guilherme Cameis Freda (CC BY-SA), Guillermo Andreo (CC BY-NC), Renato dos Santos (CC BY-NC), fernandohofmann (CC BY-NC)
- Codorna-amarela, *Nothura maculosa*: Charles Boufleur (CC BY-NC), Daniel Dias (CC BY-SA), two CC0 photos
- Viuvinha-de-óculos, *Hymenops perspicillatus*: jbio (CC BY-NC), amandapmarcon (CC BY-NC), gsmuller (CC BY-NC), Maria Luzia Dobrovosky (CC BY-NC)
- Mergulhão-caçador, *Podilymbus podiceps*: amandapmarcon (CC BY-NC), Valeria Vieira (CC BY-NC), two CC0 photos
- Borralhara-assobiadora, *Mackenziaena leachii*: Pedro Sessegolo (CC BY-NC), Marcelo Okamoto (CC BY-NC), Norton Santos (CC BY-NC), luizanjos (CC BY-NC)
- Tiê-de-topete, *Trichothraupis melanops*: amandapmarcon (CC BY-NC, two photos), moniquecb (CC BY-NC), one CC0 photo
- Falcão-peregrino, *Falco peregrinus*: inesavasconcelos (CC BY-NC, four photos)
- Beija-flor-tesoura, *Eupetomena macroura*: Charles Boufleur (CC BY-NC), Valeria Vieira (CC BY-NC), amandapmarcon (CC BY-NC), Carmen LM Tavares (CC BY-NC)
- Garça-azul, *Egretta caerulea*: Marcelo Okamoto (CC BY-NC), Néri Andrades (CC BY-NC), Szymon Bzoma (CC BY-NC), PampaSorro (CC BY)
- Calhandra-de-três-rabos, *Mimus triurus*: nataliagoulart (CC BY-NC), Marcelo Okamoto (CC BY-NC, two photos), Giovanni Ribeiro Salvatori (CC BY)
- Colhereiro, *Platalea ajaja*: Szymon Bzoma (CC BY-NC), Néri Andrades (CC BY-NC), two CC0 photos
- Tovaca-campainha, *Chamaeza campanisona*: Diogo Loretto (CC BY-NC, two photos), vinicius_s_domingues (CC BY), Bruno Luka de Souza Bambirra Silveira (CC BY)
- Beija-flor-de-veste-preta, *Anthracothorax nigricollis*: Rafa Weber Deprá (CC BY-NC), Valeria Vieira (CC BY-NC, three photos)
- Biguatinga, *Anhinga anhinga*: inesavasconcelos (CC BY-NC), Antonio Amaral (CC BY-NC), Pedro Henrique Maloso Ramos (CC BY), birdaro (CC BY-NC)
- Sovi, *Ictinia plumbea*: jefferson_silva (CC BY-NC, two photos), Valeria Vieira (CC BY-NC), one CC0 photo
- Marreca-pardinha, *Anas flavirostris*: Néri Andrades (CC BY-NC), three CC0 photos
- Gralha-picaça, *Cyanocorax chrysops*: Valeria Vieira (CC BY-NC), Martin Klippel (CC BY-NC), fernandohofmann (CC BY-NC), one CC0 photo
- Gavião-preto, *Buteogallus urubitinga*: Luciano Silveira (CC BY-SA), Valeria Vieira (CC BY-NC), Mauricio Silvera (CC BY-NC), Marcelo Okamoto (CC BY-NC)
- Guaxe, *Cacicus haemorrhous*: Instituto Prota (CC BY-NC), Patrícia Nicoloso (CC BY-NC), Jonathan Lorencetti Ehlert (CC BY-SA), fernandohofmann (CC BY-NC)
- Curicaca, *Theristicus caudatus*: Jorge Luiz dos Santos (CC BY-NC), Registros do Projeto BioIF (CC BY-NC), Gabriela Adami Menegolla (CC BY-NC), Carlos Eduardo de Noronha (CC BY-NC)
- Papa-piri, *Tachuris rubrigastra* (all from Rio Grande do Sul): RAFAEL (CC BY-NC), Lindolfo Souto (CC BY), Eduardo Augusto Ferreira (CC BY-NC), CRISTINA RAPPA (CC BY-NC)
- Maçarico-pintado, *Actitis macularius*: Guillermo Andreo (CC BY-NC, two photos), vinicius_s_domingues (CC BY), one CC0 photo
- Guaracava-grande, *Elaenia spectabilis*: Valeria Vieira (CC BY-NC, two photos), Guillermo Andreo (CC BY-NC), one CC0 photo
- Surucuá-variado, *Trogon surrucura*: Valeria Vieira (CC BY-NC, two photos), amandapmarcon (CC BY-NC, two photos)
- Saracura-carijó, *Pardirallus maculatus*: Júlia Enick (CC BY-NC), Guillermo Andreo (CC BY-NC), Valeria Vieira (CC BY-NC), one CC0 photo
- Falcão-relógio, *Micrastur semitorquatus*: jefferson_silva (CC BY-NC), Ingrid Schumann Sessegolo (CC BY-NC-SA, two photos), joanatomazelli (CC BY-NC)
- Amarelinho-do-junco, *Pseudocolopteryx flaviventris*: Daniel Dias (CC BY-SA), Guillermo Andreo (CC BY-NC), Ronaldo Garcia (CC BY-NC), Fábio Max Marschner Mayer (CC BY-NC)
- Bem-te-vi-pirata, *Legatus leucophaius*: Raphael (CC BY-NC), andrebozz (CC BY-NC), Mahelen (CC BY-NC), fernandohofmann (CC BY-NC)
- Maçarico-de-perna-amarela, *Tringa flavipes*: Néri Andrades (CC BY-NC), PampaSorro (CC BY), Guillermo Andreo (CC BY-NC), Bruno Grassi (CC BY-NC)
- Bico-reto-azul, *Heliomaster furcifer*: Jarbas Mattos (CC BY-NC), nataliagoulart (CC BY-NC), Alan Hentz (CC BY-NC), one CC0 photo
- Coleiro-do-brejo, *Sporophila collaris*: Néri Andrades (CC BY-NC), Valeria Vieira (CC BY-NC), amandapmarcon (CC BY-NC), one CC0 photo
- Urubu-de-cabeça-amarela, *Cathartes burrovianus*: Valeria Vieira (CC BY-NC), Néri Andrades (CC BY), Luciano Silveira (CC BY-SA), one CC0 photo
- Gavião-asa-de-telha, *Parabuteo unicinctus*: Valeria Vieira (CC BY-NC), Wagner d'Oliveira Alvim (CC BY-NC), Ingrid Schumann Sessegolo (CC BY-NC-SA), Szymon Bzoma (CC BY-NC)
- Gavião-pernilongo, *Geranospiza caerulescens*: edinabio (CC BY-NC), vinicius_s_domingues (CC BY), Pedro Jordon togni (CC BY-NC), Guillermo Andreo (CC BY-NC)
- Corucão, *Chordeiles nacunda*: Daniel Dias (CC BY-SA), Eduardo Augusto Ferreira (CC BY-NC), Carmen LM Tavares (CC BY-NC), Ronaldo Garcia (CC BY-NC)
- Gaturamo-bandeira, *Chlorophonia cyanea*: Valeria Vieira (CC BY-NC, two photos), amandapmarcon (CC BY-NC, two photos)
- Tiê-de-bando, *Habia rubica*: Donald Davesne (CC BY), Rafael Rosa (CC BY-SA), Jonathan Lorencetti Ehlert (CC BY-SA), M. A. Lagares (CC BY-NC)
- Ferreirinho-relógio, *Todirostrum cinereum*: fernandohofmann (CC BY-NC), amandapmarcon (CC BY-NC), two CC0 photos
- Marreca-cabocla, *Dendrocygna autumnalis*: Guillermo Andreo (CC BY-NC, two photos), Valeria Vieira (CC BY-NC), one CC0 photo
- Gavião-de-rabo-branco, *Geranoaetus albicaudatus*: Juliana Nascimento Martins (CC BY-NC), José Carlos Merino Mombach (CC BY-NC), amandapmarcon (CC BY-NC), one CC0 photo
- Tuju, *Lurocalis semitorquatus*: Guillermo Andreo (CC BY-NC), Valeria Vieira (CC BY-NC, two photos), one CC0 photo
- Papa-lagarta-acanelado, *Coccyzus melacoryphus*: PampaSorro (CC BY), Guillermo Andreo (CC BY-NC), Nereston (Nelinho) Camargo (CC BY-NC), Pablo Edgardo Lucconi Grisolia (CC BY-NC)
- Pato-do-mato, *Cairina moschata*: Danielly Cortes (CC BY-NC), frrfreitas (CC BY-NC), ketheleen (CC BY-NC), jaquescariott (CC BY-NC)
- Peixe-frito-pavonino, *Dromococcyx pavoninus*: RAFAEL (CC BY-NC), Charles Boufleur (CC BY-NC), Valeria Vieira (CC BY-NC), Guillermo Andreo (CC BY-NC)
- João-botina-do-brejo, *Phacellodomus ferrugineigula*: Guillermo Andreo (CC BY-NC), PampaSorro (CC BY), two CC0 photos
- Tico-tico-do-banhado, *Donacospiza albifrons*: Daniel Dias (CC BY-SA), vinicius_s_domingues (CC BY), amandapmarcon (CC BY-NC), PampaSorro (CC BY)
- Batuíra-de-coleira, *Anarhynchus collaris*: Bruno Luka de Souza Bambirra Silveira (CC BY), amandapmarcon (CC BY-NC), Guillermo Andreo (CC BY-NC, two photos)
- Azulão, *Cyanoloxia brissonii*: Valeria Vieira (CC BY-NC, two photos), Marcelo Okamoto (CC BY-NC), one CC0 photo
- Sanhaço-de-fogo, *Piranga flava*: Valeria Vieira (CC BY-NC, two photos), Rafa Weber Deprá (CC BY-NC), one CC0 photo
- Beija-flor-de-banda-branca, *Chrysuronia versicolor*: Guillermo Andreo (CC BY-NC, four photos)
- Guaracava-de-crista-alaranjada, *Myiopagis viridicata*: José Carlos Merino Mombach (CC BY-NC), Carlos Eduardo Agne (CC BY-NC), amandapmarcon (CC BY-NC), one CC0 photo
- Bate-bico, *Phleocryptes melanops*: Lindolfo Souto (CC BY), Donald Pendleton (CC BY-NC), João Vitor Andriola (CC BY-NC), jefferson_silva (CC BY-NC)
- Barulhento, *Euscarthmus meloryphus*: Valeria Vieira (CC BY-NC), Carlos Eduardo Agne (CC BY-NC), Luis Eduardo Santos (CC BY-NC), Martin (CC BY-NC)
- Bacurau, *Nyctidromus albicollis*: Helena Mendes Wamser (CC BY-NC), Rodrigo Paiva Lázaro (CC BY, two photos), Celso Henrique Varela Rios (CC BY)
- Fragata, *Fregata magnificens*: amandapmarcon (CC BY-NC), Marcelo Okamoto (CC BY-NC), Luiz Ramalho (CC BY-NC), eduardovieira17 (CC BY-NC)
- Primavera, *Nengetus cinereus*: Carmen LM Tavares (CC BY-NC, two photos), Santiago Mailhos (CC BY-NC), Valeria Vieira (CC BY-NC)
- Coró-coró, *Mesembrinibis cayennensis*: fernandohofmann (CC BY-NC), Emily Balbinó Balestrin (CC BY-NC), Guillermo Andreo (CC BY-NC), one CC0 photo
- Gavião-gato, *Leptodon cayanensis*: amandapmarcon (CC BY-NC), roberto_c_richard (CC BY-NC, two photos), one CC0 photo
- Acauã, *Herpetotheres cachinnans*: Guillermo Andreo (CC BY-NC), eduardovieira17 (CC BY-NC), Barna Takats (CC BY-NC), Renato dos Santos (CC BY-NC)
- Tucano-de-bico-verde, *Ramphastos dicolorus*: Michel Pick (CC BY), Edith Mello (CC BY-NC), Viviane (CC BY-NC), vinicius_s_domingues (CC BY)
- Falcão-de-coleira, *Falco femoralis*: amandapmarcon (CC BY-NC), three CC0 photos
- Canário-do-campo, *Emberizoides herbicola*: Valeria Vieira (CC BY-NC), Manequinho Correia (CC BY-NC), Guillermo Andreo (CC BY-NC), one CC0 photo
- Alegrinho-trinador, *Serpophaga griseicapilla*: Valeria Vieira (CC BY-NC), Eduardo Medina (CC BY-NC), fernandohofmann (CC BY-NC), one CC0 photo
- Andorinha-de-bando, *Hirundo rustica*: Néri Andrades (CC BY-NC), Fábio Max Marschner Mayer (CC BY-NC), Guillermo Andreo (CC BY-NC), one CC0 photo
- Patinho, *Platyrinchus mystaceus*: amandapmarcon (CC BY-NC), Carlos Eduardo Agne (CC BY-NC), Cassiana Aguiar (CC BY-NC), Ingrid Schumann Sessegolo (CC BY-NC-SA)
- Marreca-parda, *Anas georgica*: Szymon Bzoma (CC BY-NC), Ingrid Schumann Sessegolo (CC BY-NC-SA), Bruno Lima (CC BY-NC), one CC0 photo
- Mergulhão-de-orelha-branca, *Rollandia rolland*: Charles Boufleur (CC BY-NC), Guillermo Andreo (CC BY-NC), Néri Andrades (CC BY-NC), one CC0 photo
- Cabecinha-castanha, *Thlypopsis pyrrhocoma*: fernandohofmann (CC BY-NC), ayan_fleischmann (CC BY-NC), two CC0 photos
- Cigarra-bambu, *Haplospiza unicolor*: Valeria Vieira (CC BY-NC), Miguel A. Paixão (CC BY), Rodrigo Paiva Lázaro (CC BY), Wagner Nogueira (CC BY-NC)
- Pavó, *Pyroderus scutatus*: RAFAEL (CC BY-NC), vinicius_s_domingues (CC BY), Charles Boufleur (CC BY-NC), one CC0 photo
- Carqueja-de-bico-amarelo, *Fulica leucoptera*: Szymon Bzoma (CC BY-NC), Ingrid Schumann Sessegolo (CC BY-NC-SA), Néri Andrades (CC BY-NC), Wagner d'Oliveira Alvim (CC BY-NC)
- Sabiá-una, *Turdus flavipes*: amandapmarcon (CC BY-NC, two photos), Michael Alexander Schweitzer (CC BY-NC-SA), one CC0 photo
- Tucanuçu, *Ramphastos toco*: Daniel Dias (CC BY-SA), Pedro Sessegolo (CC BY-NC), Isabelle Koschier (CC BY-NC), caua_coimbra (CC BY-NC)
- Cabeçudo, *Leptopogon amaurocephalus*: Carlos Eduardo Agne (CC BY-NC), José Carlos Merino Mombach (CC BY-NC), fernandohofmann (CC BY-NC), amandapmarcon (CC BY-NC)
- Flamingo-chileno, *Phoenicopterus chilensis*: Ronaldo Garcia (CC BY-NC, two photos), jefferson_silva (CC BY-NC), Luís A. Funez (CC BY-NC)
- Frango-d'água-azul, *Porphyrio martinica*: Ingrid Schumann Sessegolo (CC BY-NC-SA), Guillermo Andreo (CC BY-NC), tschtl (CC BY-NC), one CC0 photo
- Mergulhão-grande, *Podiceps major*: Charles Boufleur (CC BY-NC), Guillermo Andreo (CC BY-NC), two CC0 photos
- Lavadeira-mascarada, *Fluvicola nengeta*: Néri Andrades (CC BY-NC), Guillermo Andreo (CC BY-NC, two photos), Peter Chen 2.0 (CC BY)
- Águia-pescadora, *Pandion haliaetus*: Néri Andrades (CC BY-NC), Marcelo Okamoto (CC BY-NC), vinicius_s_domingues (CC BY), eduardovieira17 (CC BY-NC)
- Capororoca, *Coscoroba coscoroba*: Luciano Silveira (CC BY-SA, two photos), Valeria Vieira (CC BY-NC), Jonas Rosoni (CC BY-NC)
- Bacurau-chintã, *Setopagis parvula*: Guillermo Andreo (CC BY-NC), Danielly Cortes (CC BY-NC), Martin Klippel (CC BY-NC), one CC0 photo
- Tuiuiú, *Jabiru mycteria*: Ingrid Schumann Sessegolo (CC BY-NC-SA), Eduardo Medina (CC BY-NC), leovargas (CC BY-NC), one CC0 photo
- Marreca-toicinho, *Anas bahamensis*: Geancarlo Merighi (CC BY-NC), eduardovieira17 (CC BY-NC), two CC0 photos
- Marreca-caucau, *Nomonyx dominicus*: Valeria Vieira (CC BY-NC), ronaldo_alves1 (CC BY-NC), eduardovieira17 (CC BY-NC, two photos)
- Coruja-do-mato, *Strix virgata*: Guillermo Andreo (CC BY-NC), Leandro Rezende (CC BY-NC), Marcelo Renan de Deus Santos (CC BY-NC), one CC0 photo
- Socoí-amarelo, *Botaurus involucris*: Edith Mello (CC BY-NC), Valeria Vieira (CC BY-NC), Donald Pendleton (CC BY-NC), Fábio Max Marschner Mayer (CC BY-NC)
- Gavião-tesoura, *Elanoides forficatus*: Guillermo Andreo (CC BY-NC), Bruno Luka de Souza Bambirra Silveira (CC BY), amandapmarcon (CC BY-NC), one CC0 photo
- Gibão-de-couro, *Hirundinea ferruginea*: Luciano Silveira (CC BY-SA, two photos), Valeria Vieira (CC BY-NC), one CC0 photo
- Guaracava-de-crista-branca, *Elaenia albiceps chilensis*: Valeria Vieira (CC BY-NC), ronaldo_alves1 (CC BY-NC), Giovanni B. Pupin (CC BY-NC), Felipe Kenzo Aoyagui (CC BY-NC)
- Pernilongo-de-costas-brancas, *Himantopus mexicanus melanurus*: Luciano Silveira (CC BY-SA), Daniel Dias (CC BY-SA), two CC0 photos
