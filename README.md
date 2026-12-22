# Aves de La Ceibona · Birds of La Ceibona

Ilustraciones al estilo kachō-e de las aves que se escuchan en La Ceibona,
Costa Rica. Son de dominio público ([CC0 1.0](LICENSE)): úselas como quiera,
sin pedir permiso.

Kachō-e style illustrations of the birds heard at La Ceibona, Costa Rica.
They are in the public domain ([CC0 1.0](LICENSE)): use them however you like,
no permission needed.

## Español

Cada especie tiene dos poses, en PNG con fondo transparente:
`<género>-<especie>.png` (posada) y `<género>-<especie>-2.png` (en vuelo), en
[`illustrations/`](illustrations/). Los nombres de archivo usan el nombre
científico, como los archivos del
[HABirdDashboard](https://github.com/adamoberley/HABirdDashboard) y de
[Birdsong](https://github.com/dopeytree/birdsong). La lista con nombres en
español e inglés está en [`especies.csv`](especies.csv) (nombres de las listas
de BirdNET).

**Cómo se hicieron.** Generadas con IA (Google Gemini 2.5 Flash Image) con el
proceso del HABirdDashboard, basado en AvianVisitors de Teddy Warner. El estilo
sigue los grabados japoneses kachō-e de dominio público (Ohara Koson y otros;
Rijksmuseum, vía Wikimedia Commons); como referencia de cada especie se usaron
fotos de Wikipedia. Notas de especie, selección y retoque: Guillermo Durán.
Recortadas con BiRefNet.

Las aves se escuchan con una estación BirdNET-Pi; sus detecciones son públicas
en BirdWeather ([estación 32084](https://app.birdweather.com/stations/32084)) y
se ven en <https://laceibona-aves.pages.dev>.

No hace falta dar crédito, pero se agradece un enlace a este repositorio.

## English

Each species has two poses, as PNGs with a transparent background:
`<genus>-<species>.png` (perched) and `<genus>-<species>-2.png` (in flight), in
[`illustrations/`](illustrations/). Files are named by scientific name, as in
[HABirdDashboard](https://github.com/adamoberley/HABirdDashboard) and
[Birdsong](https://github.com/dopeytree/birdsong). The list with Spanish and
English names is in [`especies.csv`](especies.csv) (names from BirdNET's label
lists).

**How they were made.** Generated with AI (Google Gemini 2.5 Flash Image) using
the HABirdDashboard pipeline, based on Teddy Warner's AvianVisitors. The style
follows public-domain Japanese kachō-e woodblock prints (Ohara Koson and
others; Rijksmuseum, via Wikimedia Commons); Wikipedia photos served as each
species' reference. Species notes, selection and retouching: Guillermo Durán.
Cut out with BiRefNet.

The birds are heard by a BirdNET-Pi station; its detections are public on
BirdWeather ([station 32084](https://app.birdweather.com/stations/32084)) and
shown at <https://laceibona-aves.pages.dev>.

Credit isn't required, but a link back to this repository is appreciated.

## Actualizar · Updating

    python3 tools/actualizar.py

Copia las ilustraciones nuevas desde la carpeta de trabajo, hace las vistas
previas y reescribe `especies.csv` y la galería. · Copies new illustrations
from the working folder, makes the previews, and rewrites `especies.csv` and
the gallery.

## Galería · Gallery

<!-- gallery: written by tools/actualizar.py -->
70 especies, 139 ilustraciones · 70 species, 139 illustrations

| | |
|---|---|
| <a href="illustrations/amazona-albifrons.png"><img src="previews/amazona-albifrons.webp" height="100" alt=""></a> <a href="illustrations/amazona-albifrons-2.png"><img src="previews/amazona-albifrons-2.webp" height="100" alt=""></a> | <i>Amazona albifrons</i><br>Amazona Frentialba<br>White-fronted Parrot |
| <a href="illustrations/amazona-auropalliata.png"><img src="previews/amazona-auropalliata.webp" height="100" alt=""></a> <a href="illustrations/amazona-auropalliata-2.png"><img src="previews/amazona-auropalliata-2.webp" height="100" alt=""></a> | <i>Amazona auropalliata</i><br>Amazona Nuquigualda<br>Yellow-naped Parrot |
| <a href="illustrations/antrostomus-rufus.png"><img src="previews/antrostomus-rufus.webp" height="100" alt=""></a> <a href="illustrations/antrostomus-rufus-2.png"><img src="previews/antrostomus-rufus-2.webp" height="100" alt=""></a> | <i>Antrostomus rufus</i><br>Chotacabras Colorado<br>Rufous Nightjar |
| <a href="illustrations/ara-macao.png"><img src="previews/ara-macao.webp" height="100" alt=""></a> <a href="illustrations/ara-macao-2.png"><img src="previews/ara-macao-2.webp" height="100" alt=""></a> | <i>Ara macao</i><br>Guacamayo Macao<br>Scarlet Macaw |
| <a href="illustrations/aulacorhynchus-prasinus.png"><img src="previews/aulacorhynchus-prasinus.webp" height="100" alt=""></a> <a href="illustrations/aulacorhynchus-prasinus-2.png"><img src="previews/aulacorhynchus-prasinus-2.webp" height="100" alt=""></a> | <i>Aulacorhynchus prasinus</i><br>Tucanete Esmeralda<br>Northern Emerald-Toucanet |
| <a href="illustrations/baryphthengus-martii.png"><img src="previews/baryphthengus-martii.webp" height="100" alt=""></a> <a href="illustrations/baryphthengus-martii-2.png"><img src="previews/baryphthengus-martii-2.webp" height="100" alt=""></a> | <i>Baryphthengus martii</i><br>Momoto Yeruvá Occidental<br>Rufous Motmot |
| <a href="illustrations/botaurus-exilis.png"><img src="previews/botaurus-exilis.webp" height="100" alt=""></a> <a href="illustrations/botaurus-exilis-2.png"><img src="previews/botaurus-exilis-2.webp" height="100" alt=""></a> | <i>Botaurus exilis</i><br>Avetorillo Americano<br>Least Bittern |
| <a href="illustrations/brotogeris-jugularis.png"><img src="previews/brotogeris-jugularis.webp" height="100" alt=""></a> <a href="illustrations/brotogeris-jugularis-2.png"><img src="previews/brotogeris-jugularis-2.webp" height="100" alt=""></a> | <i>Brotogeris jugularis</i><br>Catita Churica<br>Orange-chinned Parakeet |
| <a href="illustrations/buteo-brachyurus.png"><img src="previews/buteo-brachyurus.webp" height="100" alt=""></a> <a href="illustrations/buteo-brachyurus-2.png"><img src="previews/buteo-brachyurus-2.webp" height="100" alt=""></a> | <i>Buteo brachyurus</i><br>Busardo Colicorto<br>Short-tailed Hawk |
| <a href="illustrations/calidris-bairdii.png"><img src="previews/calidris-bairdii.webp" height="100" alt=""></a> <a href="illustrations/calidris-bairdii-2.png"><img src="previews/calidris-bairdii-2.webp" height="100" alt=""></a> | <i>Calidris bairdii</i><br>Correlimos de Baird<br>Baird's Sandpiper |
| <a href="illustrations/camptostoma-imberbe.png"><img src="previews/camptostoma-imberbe.webp" height="100" alt=""></a> <a href="illustrations/camptostoma-imberbe-2.png"><img src="previews/camptostoma-imberbe-2.webp" height="100" alt=""></a> | <i>Camptostoma imberbe</i><br>Mosquerito Imberbe<br>Northern Beardless-Tyrannulet |
| <a href="illustrations/campylorhynchus-rufinucha.png"><img src="previews/campylorhynchus-rufinucha.webp" height="100" alt=""></a> <a href="illustrations/campylorhynchus-rufinucha-2.png"><img src="previews/campylorhynchus-rufinucha-2.webp" height="100" alt=""></a> | <i>Campylorhynchus rufinucha</i><br>Cucarachero Nuquirrufo<br>Rufous-naped Wren |
| <a href="illustrations/cantorchilus-modestus.png"><img src="previews/cantorchilus-modestus.webp" height="100" alt=""></a> <a href="illustrations/cantorchilus-modestus-2.png"><img src="previews/cantorchilus-modestus-2.webp" height="100" alt=""></a> | <i>Cantorchilus modestus</i><br>Cucarachero Modesto<br>Cabanis's Wren |
| <a href="illustrations/chiroxiphia-linearis.png"><img src="previews/chiroxiphia-linearis.webp" height="100" alt=""></a> <a href="illustrations/chiroxiphia-linearis-2.png"><img src="previews/chiroxiphia-linearis-2.webp" height="100" alt=""></a> | <i>Chiroxiphia linearis</i><br>Saltarín Colilargo<br>Long-tailed Manakin |
| <a href="illustrations/claravis-pretiosa.png"><img src="previews/claravis-pretiosa.webp" height="100" alt=""></a> <a href="illustrations/claravis-pretiosa-2.png"><img src="previews/claravis-pretiosa-2.webp" height="100" alt=""></a> | <i>Claravis pretiosa</i><br>Tortolita Azulada<br>Blue Ground Dove |
| <a href="illustrations/coccyzus-erythropthalmus.png"><img src="previews/coccyzus-erythropthalmus.webp" height="100" alt=""></a> <a href="illustrations/coccyzus-erythropthalmus-2.png"><img src="previews/coccyzus-erythropthalmus-2.webp" height="100" alt=""></a> | <i>Coccyzus erythropthalmus</i><br>Cuclillo Piquinegro<br>Black-billed Cuckoo |
| <a href="illustrations/colinus-cristatus.png"><img src="previews/colinus-cristatus.webp" height="100" alt=""></a> <a href="illustrations/colinus-cristatus-2.png"><img src="previews/colinus-cristatus-2.webp" height="100" alt=""></a> | <i>Colinus cristatus</i><br>Colín Crestudo<br>Crested Bobwhite |
| <a href="illustrations/columbina-inca.png"><img src="previews/columbina-inca.webp" height="100" alt=""></a> <a href="illustrations/columbina-inca-2.png"><img src="previews/columbina-inca-2.webp" height="100" alt=""></a> | <i>Columbina inca</i><br>Tortolita Mexicana<br>Inca Dove |
| <a href="illustrations/contopus-cinereus.png"><img src="previews/contopus-cinereus.webp" height="100" alt=""></a> <a href="illustrations/contopus-cinereus-2.png"><img src="previews/contopus-cinereus-2.webp" height="100" alt=""></a> | <i>Contopus cinereus</i><br>Pibí Tropical<br>Tropical Pewee |
| <a href="illustrations/contopus-sordidulus.png"><img src="previews/contopus-sordidulus.webp" height="100" alt=""></a> <a href="illustrations/contopus-sordidulus-2.png"><img src="previews/contopus-sordidulus-2.webp" height="100" alt=""></a> | <i>Contopus sordidulus</i><br>Pibí Occidental<br>Western Wood-Pewee |
| <a href="illustrations/crypturellus-soui.png"><img src="previews/crypturellus-soui.webp" height="100" alt=""></a> <a href="illustrations/crypturellus-soui-2.png"><img src="previews/crypturellus-soui-2.webp" height="100" alt=""></a> | <i>Crypturellus soui</i><br>Tinamú Chico<br>Little Tinamou |
| <a href="illustrations/dives-dives.png"><img src="previews/dives-dives.webp" height="100" alt=""></a> <a href="illustrations/dives-dives-2.png"><img src="previews/dives-dives-2.webp" height="100" alt=""></a> | <i>Dives dives</i><br>Zanate Cantor<br>Melodious Blackbird |
| <a href="illustrations/dromococcyx-phasianellus.png"><img src="previews/dromococcyx-phasianellus.webp" height="100" alt=""></a> <a href="illustrations/dromococcyx-phasianellus-2.png"><img src="previews/dromococcyx-phasianellus-2.webp" height="100" alt=""></a> | <i>Dromococcyx phasianellus</i><br>Cuclillo Faisán<br>Pheasant Cuckoo |
| <a href="illustrations/dryocopus-lineatus.png"><img src="previews/dryocopus-lineatus.webp" height="100" alt=""></a> <a href="illustrations/dryocopus-lineatus-2.png"><img src="previews/dryocopus-lineatus-2.webp" height="100" alt=""></a> | <i>Dryocopus lineatus</i><br>Picamaderos Listado<br>Lineated Woodpecker |
| <a href="illustrations/electron-platyrhynchum.png"><img src="previews/electron-platyrhynchum.webp" height="100" alt=""></a> <a href="illustrations/electron-platyrhynchum-2.png"><img src="previews/electron-platyrhynchum-2.webp" height="100" alt=""></a> | <i>Electron platyrhynchum</i><br>Momoto Picoancho<br>Broad-billed Motmot |
| <a href="illustrations/empidonax-flaviventris.png"><img src="previews/empidonax-flaviventris.webp" height="100" alt=""></a> <a href="illustrations/empidonax-flaviventris-2.png"><img src="previews/empidonax-flaviventris-2.webp" height="100" alt=""></a> | <i>Empidonax flaviventris</i><br>Mosquero Ventriamarillo<br>Yellow-bellied Flycatcher |
| <a href="illustrations/eumomota-superciliosa.png"><img src="previews/eumomota-superciliosa.webp" height="100" alt=""></a> <a href="illustrations/eumomota-superciliosa-2.png"><img src="previews/eumomota-superciliosa-2.webp" height="100" alt=""></a> | <i>Eumomota superciliosa</i><br>Momoto Cejiazul<br>Turquoise-browed Motmot |
| <a href="illustrations/euphonia-affinis.png"><img src="previews/euphonia-affinis.webp" height="100" alt=""></a> <a href="illustrations/euphonia-affinis-2.png"><img src="previews/euphonia-affinis-2.webp" height="100" alt=""></a> | <i>Euphonia affinis</i><br>Eufonia Matorralera<br>Scrub Euphonia |
| <a href="illustrations/euphonia-hirundinacea.png"><img src="previews/euphonia-hirundinacea.webp" height="100" alt=""></a> <a href="illustrations/euphonia-hirundinacea-2.png"><img src="previews/euphonia-hirundinacea-2.webp" height="100" alt=""></a> | <i>Euphonia hirundinacea</i><br>Eufonia Gorjiamarilla<br>Yellow-throated Euphonia |
| <a href="illustrations/eupsittula-canicularis.png"><img src="previews/eupsittula-canicularis.webp" height="100" alt=""></a> <a href="illustrations/eupsittula-canicularis-2.png"><img src="previews/eupsittula-canicularis-2.webp" height="100" alt=""></a> | <i>Eupsittula canicularis</i><br>Aratinga Frentinaranja<br>Orange-fronted Parakeet |
| <a href="illustrations/glaucidium-brasilianum.png"><img src="previews/glaucidium-brasilianum.webp" height="100" alt=""></a> <a href="illustrations/glaucidium-brasilianum-2.png"><img src="previews/glaucidium-brasilianum-2.webp" height="100" alt=""></a> | <i>Glaucidium brasilianum</i><br>Mochuelo Caburé<br>Ferruginous Pygmy-Owl |
| <a href="illustrations/herpetotheres-cachinnans.png"><img src="previews/herpetotheres-cachinnans.webp" height="100" alt=""></a> <a href="illustrations/herpetotheres-cachinnans-2.png"><img src="previews/herpetotheres-cachinnans-2.webp" height="100" alt=""></a> | <i>Herpetotheres cachinnans</i><br>Halcón Reidor<br>Laughing Falcon |
| <a href="illustrations/hydroprogne-caspia.png"><img src="previews/hydroprogne-caspia.webp" height="100" alt=""></a> <a href="illustrations/hydroprogne-caspia-2.png"><img src="previews/hydroprogne-caspia-2.webp" height="100" alt=""></a> | <i>Hydroprogne caspia</i><br>Pagaza Piquirroja<br>Caspian Tern |
| <a href="illustrations/lepidocolaptes-souleyetii.png"><img src="previews/lepidocolaptes-souleyetii.webp" height="100" alt=""></a> <a href="illustrations/lepidocolaptes-souleyetii-2.png"><img src="previews/lepidocolaptes-souleyetii-2.webp" height="100" alt=""></a> | <i>Lepidocolaptes souleyetii</i><br>Trepatroncos Cabecirrayado<br>Streak-headed Woodcreeper |
| <a href="illustrations/leptotila-verreauxi.png"><img src="previews/leptotila-verreauxi.webp" height="100" alt=""></a> <a href="illustrations/leptotila-verreauxi-2.png"><img src="previews/leptotila-verreauxi-2.webp" height="100" alt=""></a> | <i>Leptotila verreauxi</i><br>Paloma Montaraz Común<br>White-tipped Dove |
| <a href="illustrations/lophostrix-cristata.png"><img src="previews/lophostrix-cristata.webp" height="100" alt=""></a> <a href="illustrations/lophostrix-cristata-2.png"><img src="previews/lophostrix-cristata-2.webp" height="100" alt=""></a> | <i>Lophostrix cristata</i><br>Búho Corniblanco<br>Crested Owl |
| <a href="illustrations/megarynchus-pitangua.png"><img src="previews/megarynchus-pitangua.webp" height="100" alt=""></a> <a href="illustrations/megarynchus-pitangua-2.png"><img src="previews/megarynchus-pitangua-2.webp" height="100" alt=""></a> | <i>Megarynchus pitangua</i><br>Bienteveo Pitanguá<br>Boat-billed Flycatcher |
| <a href="illustrations/megascops-choliba.png"><img src="previews/megascops-choliba.webp" height="100" alt=""></a> <a href="illustrations/megascops-choliba-2.png"><img src="previews/megascops-choliba-2.webp" height="100" alt=""></a> | <i>Megascops choliba</i><br>Autillo Chóliba<br>Tropical Screech-Owl |
| <a href="illustrations/megascops-cooperi.png"><img src="previews/megascops-cooperi.webp" height="100" alt=""></a> <a href="illustrations/megascops-cooperi-2.png"><img src="previews/megascops-cooperi-2.webp" height="100" alt=""></a> | <i>Megascops cooperi</i><br>Autillo de Manglar<br>Pacific Screech-Owl |
| <a href="illustrations/melanerpes-hoffmannii.png"><img src="previews/melanerpes-hoffmannii.webp" height="100" alt=""></a> <a href="illustrations/melanerpes-hoffmannii-2.png"><img src="previews/melanerpes-hoffmannii-2.webp" height="100" alt=""></a> | <i>Melanerpes hoffmannii</i><br>Carpintero de Hoffmann<br>Hoffmann's Woodpecker |
| <a href="illustrations/melanerpes-rubricapillus.png"><img src="previews/melanerpes-rubricapillus.webp" height="100" alt=""></a> <a href="illustrations/melanerpes-rubricapillus-2.png"><img src="previews/melanerpes-rubricapillus-2.webp" height="100" alt=""></a> | <i>Melanerpes rubricapillus</i><br>Carpintero Coronirrojo<br>Red-crowned Woodpecker |
| <a href="illustrations/mesembrinibis-cayennensis.png"><img src="previews/mesembrinibis-cayennensis.webp" height="100" alt=""></a> <a href="illustrations/mesembrinibis-cayennensis-2.png"><img src="previews/mesembrinibis-cayennensis-2.webp" height="100" alt=""></a> | <i>Mesembrinibis cayennensis</i><br>Ibis Verde<br>Green Ibis |
| <a href="illustrations/micrastur-semitorquatus.png"><img src="previews/micrastur-semitorquatus.webp" height="100" alt=""></a> <a href="illustrations/micrastur-semitorquatus-2.png"><img src="previews/micrastur-semitorquatus-2.webp" height="100" alt=""></a> | <i>Micrastur semitorquatus</i><br>Halcón Montés Collarejo<br>Collared Forest-Falcon |
| <a href="illustrations/momotus-lessonii.png"><img src="previews/momotus-lessonii.webp" height="100" alt=""></a> <a href="illustrations/momotus-lessonii-2.png"><img src="previews/momotus-lessonii-2.webp" height="100" alt=""></a> | <i>Momotus lessonii</i><br>Momoto Diademado<br>Lesson's Motmot |
| <a href="illustrations/myiarchus-nuttingi.png"><img src="previews/myiarchus-nuttingi.webp" height="100" alt=""></a> <a href="illustrations/myiarchus-nuttingi-2.png"><img src="previews/myiarchus-nuttingi-2.webp" height="100" alt=""></a> | <i>Myiarchus nuttingi</i><br>Copetón de Nutting<br>Nutting's Flycatcher |
| <a href="illustrations/myiarchus-tuberculifer.png"><img src="previews/myiarchus-tuberculifer.webp" height="100" alt=""></a> <a href="illustrations/myiarchus-tuberculifer-2.png"><img src="previews/myiarchus-tuberculifer-2.webp" height="100" alt=""></a> | <i>Myiarchus tuberculifer</i><br>Copetón Capirotado<br>Dusky-capped Flycatcher |
| <a href="illustrations/myiodynastes-maculatus.png"><img src="previews/myiodynastes-maculatus.webp" height="100" alt=""></a> <a href="illustrations/myiodynastes-maculatus-2.png"><img src="previews/myiodynastes-maculatus-2.webp" height="100" alt=""></a> | <i>Myiodynastes maculatus</i><br>Bienteveo Rayado<br>Streaked Flycatcher |
| <a href="illustrations/myiozetetes-similis.png"><img src="previews/myiozetetes-similis.webp" height="100" alt=""></a> <a href="illustrations/myiozetetes-similis-2.png"><img src="previews/myiozetetes-similis-2.webp" height="100" alt=""></a> | <i>Myiozetetes similis</i><br>Bienteveo Sociable<br>Social Flycatcher |
| <a href="illustrations/notharchus-hyperrhynchus.png"><img src="previews/notharchus-hyperrhynchus.webp" height="100" alt=""></a> <a href="illustrations/notharchus-hyperrhynchus-2.png"><img src="previews/notharchus-hyperrhynchus-2.webp" height="100" alt=""></a> | <i>Notharchus hyperrhynchus</i><br>Buco Picogordo Occidental<br>White-necked Puffbird |
| <a href="illustrations/nyctibius-grandis.png"><img src="previews/nyctibius-grandis.webp" height="100" alt=""></a> <a href="illustrations/nyctibius-grandis-2.png"><img src="previews/nyctibius-grandis-2.webp" height="100" alt=""></a> | <i>Nyctibius grandis</i><br>Nictibio Grande<br>Great Potoo |
| <a href="illustrations/nyctibius-griseus.png"><img src="previews/nyctibius-griseus.webp" height="100" alt=""></a> <a href="illustrations/nyctibius-griseus-2.png"><img src="previews/nyctibius-griseus-2.webp" height="100" alt=""></a> | <i>Nyctibius griseus</i><br>Nictibio Urutaú<br>Common Potoo |
| <a href="illustrations/nyctidromus-albicollis.png"><img src="previews/nyctidromus-albicollis.webp" height="100" alt=""></a> <a href="illustrations/nyctidromus-albicollis-2.png"><img src="previews/nyctidromus-albicollis-2.webp" height="100" alt=""></a> | <i>Nyctidromus albicollis</i><br>Chotacabras Pauraque<br>Common Pauraque |
| <a href="illustrations/pachysylvia-decurtata.png"><img src="previews/pachysylvia-decurtata.webp" height="100" alt=""></a> <a href="illustrations/pachysylvia-decurtata-2.png"><img src="previews/pachysylvia-decurtata-2.webp" height="100" alt=""></a> | <i>Pachysylvia decurtata</i><br>Verdillo Menor<br>Lesser Greenlet |
| <a href="illustrations/peucaea-ruficauda.png"><img src="previews/peucaea-ruficauda.webp" height="100" alt=""></a> <a href="illustrations/peucaea-ruficauda-2.png"><img src="previews/peucaea-ruficauda-2.webp" height="100" alt=""></a> | <i>Peucaea ruficauda</i><br>Chingolo Cabecilistado<br>Stripe-headed Sparrow |
| <a href="illustrations/piaya-cayana.png"><img src="previews/piaya-cayana.webp" height="100" alt=""></a> <a href="illustrations/piaya-cayana-2.png"><img src="previews/piaya-cayana-2.webp" height="100" alt=""></a> | <i>Piaya cayana</i><br>Cuco Ardilla Común<br>Squirrel Cuckoo |
| <a href="illustrations/pitangus-sulphuratus.png"><img src="previews/pitangus-sulphuratus.webp" height="100" alt=""></a> <a href="illustrations/pitangus-sulphuratus-2.png"><img src="previews/pitangus-sulphuratus-2.webp" height="100" alt=""></a> | <i>Pitangus sulphuratus</i><br>Bienteveo Común<br>Great Kiskadee |
| <a href="illustrations/polioptila-bilineata.png"><img src="previews/polioptila-bilineata.webp" height="100" alt=""></a> <a href="illustrations/polioptila-bilineata-2.png"><img src="previews/polioptila-bilineata-2.webp" height="100" alt=""></a> | <i>Polioptila bilineata</i><br>Perlita Cejiancha<br>White-browed Gnatcatcher |
| <a href="illustrations/psarocolius-montezuma.png"><img src="previews/psarocolius-montezuma.webp" height="100" alt=""></a> <a href="illustrations/psarocolius-montezuma-2.png"><img src="previews/psarocolius-montezuma-2.webp" height="100" alt=""></a> | <i>Psarocolius montezuma</i><br>Cacique de Moctezuma<br>Montezuma Oropendola |
| <a href="illustrations/pulsatrix-perspicillata.png"><img src="previews/pulsatrix-perspicillata.webp" height="100" alt=""></a> <a href="illustrations/pulsatrix-perspicillata-2.png"><img src="previews/pulsatrix-perspicillata-2.webp" height="100" alt=""></a> | <i>Pulsatrix perspicillata</i><br>Lechuzón de Anteojos<br>Spectacled Owl |
| <a href="illustrations/pyrocephalus-rubinus.png"><img src="previews/pyrocephalus-rubinus.webp" height="100" alt=""></a> <a href="illustrations/pyrocephalus-rubinus-2.png"><img src="previews/pyrocephalus-rubinus-2.webp" height="100" alt=""></a> | <i>Pyrocephalus rubinus</i><br>Mosquero Cardenal<br>Vermilion Flycatcher |
| <a href="illustrations/saltator-striatipectus.png"><img src="previews/saltator-striatipectus.webp" height="100" alt=""></a> <a href="illustrations/saltator-striatipectus-2.png"><img src="previews/saltator-striatipectus-2.webp" height="100" alt=""></a> | <i>Saltator striatipectus</i><br>Pepitero Listado<br>Streaked Saltator |
| <a href="illustrations/strix-virgata.png"><img src="previews/strix-virgata.webp" height="100" alt=""></a> <a href="illustrations/strix-virgata-2.png"><img src="previews/strix-virgata-2.webp" height="100" alt=""></a> | <i>Strix virgata</i><br>Cárabo Café<br>Mottled Owl |
| <a href="illustrations/thamnophilus-doliatus.png"><img src="previews/thamnophilus-doliatus.webp" height="100" alt=""></a> <a href="illustrations/thamnophilus-doliatus-2.png"><img src="previews/thamnophilus-doliatus-2.webp" height="100" alt=""></a> | <i>Thamnophilus doliatus</i><br>Batará Barrado<br>Barred Antshrike |
| <a href="illustrations/thraupis-episcopus.png"><img src="previews/thraupis-episcopus.webp" height="100" alt=""></a> <a href="illustrations/thraupis-episcopus-2.png"><img src="previews/thraupis-episcopus-2.webp" height="100" alt=""></a> | <i>Thraupis episcopus</i><br>Tangara Azuleja<br>Blue-gray Tanager |
| <a href="illustrations/trogon-caligatus.png"><img src="previews/trogon-caligatus.webp" height="100" alt=""></a> <a href="illustrations/trogon-caligatus-2.png"><img src="previews/trogon-caligatus-2.webp" height="100" alt=""></a> | <i>Trogon caligatus</i><br>Trogón Violáceo Norteño<br>Gartered Trogon |
| <a href="illustrations/trogon-melanocephalus.png"><img src="previews/trogon-melanocephalus.webp" height="100" alt=""></a> <a href="illustrations/trogon-melanocephalus-2.png"><img src="previews/trogon-melanocephalus-2.webp" height="100" alt=""></a> | <i>Trogon melanocephalus</i><br>Trogón Cabecinegro<br>Black-headed Trogon |
| <a href="illustrations/turdus-grayi.png"><img src="previews/turdus-grayi.webp" height="100" alt=""></a> <a href="illustrations/turdus-grayi-2.png"><img src="previews/turdus-grayi-2.webp" height="100" alt=""></a> | <i>Turdus grayi</i><br>Zorzal Pardo<br>Clay-colored Thrush |
| <a href="illustrations/tyrannus-melancholicus.png"><img src="previews/tyrannus-melancholicus.webp" height="100" alt=""></a> <a href="illustrations/tyrannus-melancholicus-2.png"><img src="previews/tyrannus-melancholicus-2.webp" height="100" alt=""></a> | <i>Tyrannus melancholicus</i><br>Tirano Melancólico<br>Tropical Kingbird |
| <a href="illustrations/tyto-alba-2.png"><img src="previews/tyto-alba-2.webp" height="100" alt=""></a> | <i>Tyto alba</i><br>Lechuza Común<br>Barn Owl |
| <a href="illustrations/zonotrichia-capensis.png"><img src="previews/zonotrichia-capensis.webp" height="100" alt=""></a> <a href="illustrations/zonotrichia-capensis-2.png"><img src="previews/zonotrichia-capensis-2.webp" height="100" alt=""></a> | <i>Zonotrichia capensis</i><br>Chingolo Común<br>Rufous-collared Sparrow |
<!-- /gallery -->
