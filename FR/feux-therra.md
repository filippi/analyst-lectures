# Retrouver les feux du cours dans THERRA

Choisir le feu et la date du rejeu, puis ouvrir sa **clé courte**. La carte montre où et quand le satellite a détecté de l’activité thermique. Pour retrouver le même ensemble de points dans les données téléchargées, copier sa **clé native** (`H7_TIX`). Les deux écritures désignent le même cluster. Respecter les majuscules, minuscules, tirets et traits de soulignement. [Carte THERRA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/) · [Archive scientifique THERRA v1](https://doi.org/10.5281/zenodo.24379819)

Les correspondances ci-dessous reposent sur les dates de l’étude et la position des **détections individuelles** dans le secteur du feu ou dans son périmètre cartographié. Chaque clé a aussi été retrouvée dans l’index public. Un périmètre final peut contenir plusieurs clusters, et un cluster peut réunir des foyers qui ont reçu deux noms sur le terrain. Les heures ci-dessous correspondent au début de l’intervalle temporel encodé pour chaque détection satellitaire. La bascule du vent, la condensation ou l’allumage se datent à partir des observations citées dans la fiche. Toutes les heures de ce répertoire sont en UTC. [Index public THERRA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/THERRA/H3TI/browser/manifest.json)

## Vent, advection et rupture de blocage

À Shamrock, comparer en particulier la date du récit de terrain à celle du pixel dans le contour. [Épisode du Texas](passage-depressionnaire.md) · [Bulletin NOAA](https://www.weather.gov/media/ama/StormData/2006_01.pdf) · [Périmètres MTBS](https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_MTBS_01/MapServer/63) · [Rupture de blocage](blocage.md)

| Feu et date étudiée | Clé courte · ouvrir | Clé native | Repère pour le rejeu |
|---|---|---|---|
| Gambelas, Faro · 13 juil. 2022 | [A5EVgIBizfg](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=A5EVgIBizfg) | `873911580ffffff_82018b37e000` | Détections du 12 à 22 h 38 au 14 à 12 h 58 dans les 7 km autour de Gambelas. [Étude de Faro](bibliographie.md#r40) |
| Shamrock, Texas · 1ᵉʳ janv. 2006 | [AmwnDIBDuto](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AmwnDIBDuto) | `8726c270cffffff_82010eeb6800` | Rattachement possible. Un centre de pixel dans le contour MTBS *West Zone West 7* le 3 janvier à 20 h 09. Aucun les 1ᵉʳ et 2 janvier dans ce contour. |
| Howardwick, Texas · 1ᵉʳ janv. 2006 | [Am0aCoBDuDo](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=Am0aCoBDuDo) | `8726d1a0affffff_82010ee0e800` | Douze détections dans le contour MTBS *Hardwick*, du 1ᵉʳ à 20 h 22 au 3 à 04 h 56. Feu distinct de Shamrock. |
| Chatoura, Russie · août 2010 | [ARjGrYBMWKs](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=ARjGrYBMWKs) | `87118c6adffffff_82013162ac00` | Exemple régional, secteur de 55,63° N, 39,65° E. [Witte et al.](https://acp.copernicus.org/articles/11/9287/2011/) |
| Chatoura, Russie · août 2010 | [ARjrbIBMWKs](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=ARjrbIBMWKs) | `87118eb6cffffff_82013162ac00` | Second secteur, autour de 55,51° N, 39,42° E. Les deux exemples sont localisés du 1ᵉʳ au 9 août. Le résultat publié sur la fin du blocage porte sur toute la région. |
| Rognac · 10 août 2016 | [A5aBKYBXq5w](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=A5aBKYBXq5w) | `873968129ffffff_82015eae7000` | Détections à partir de 21 h 26 dans le secteur recherché. Les vitesses diurnes viennent du retour d’expérience. [Rognac](bibliographie.md#r59) |
| Kilmore East, Victoria · 7 févr. 2009 | [C-RIaIBJjRM](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C-RIaIBJjRM) | `87be44868ffffff_820126344c00` | 80 centres à 04 h 50 dans le secteur ouest du périmètre final de Kilmore–Murrindindi. [Reconstruction](bibliographie.md#r04) |
| Kilmore East · second passage | [C-RIY4BJja4](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C-RIY4BJja4) | `87be44863ffffff_82012636b800` | Trois centres à 15 h 51 dans le même secteur. Les deux clés échantillonnent une partie du complexe. [Cartes du Victoria](https://www.ffm.vic.gov.au/history-and-incidents/past-bushfires/past-bushfire-maps) |
| Double Trouble, New Jersey · 2 juin 2002 | [AqExTIA8-t4](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AqExTIA8-t4) | `872a1314cffffff_8200f3eb7800` | Deux pixels dans le contour MTBS *Jakes Branch* le 3 juin à 03 h 09, soit le 2 juin à 23 h 09 locales. [Mélange vertical](bibliographie.md#r06) |
| Devil Fire, Californie · août 2003 | [AoNrcYA_TEs](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoNrcYA_TEs) | `872836b71ffffff_8200fd312c00` | Cinquante centres de pixels dans le contour MTBS du 27 au 31 août. [Dessèchement nocturne](bibliographie.md#r08) |

## Brises, relief et transport de brandons

Un même feu peut servir à étudier plusieurs phénomènes. Le Camp Fire illustre le vent sous le relief et le transport à longue distance de brandons.

| Feu et date étudiée | Clé courte · ouvrir | Clé native | Repère pour le rejeu |
|---|---|---|---|
| D’Estrées Bay, Kangaroo Island · 8 déc. 2007 | [C5FLQIBHV_M](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C5FLQIBHV_M) | `87b914b40ffffff_82011d5fcc00` | Secteur de la rencontre de brises. [Peace et al.](bibliographie.md#r10) |
| Camp Fire, Californie · 8 nov. 2018 | [AoFKAYBb5Hw](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoFKAYBb5Hw) | `872814a01ffffff_82016f91f000` | Feu de Paradise. [Vent et relief](bibliographie.md#r05) · [Transport de brandons](bibliographie.md#r33) |
| Airport Fire, Californie · sept. 2024 | [ApoIXIBm31Y](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=ApoIXIBm31Y) | `8729a085cffffff_82019b7d5800` | Incendie de Californie du Sud étudié pour son extension latérale. [McRae](bibliographie.md#r13) |
| Waroona · 6–8 janv. 2016 | [DJk4AoBWi_E](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=DJk4AoBWi_E) | `87c993802ffffff_82015a2fc400` | Secteur du feu en Australie-Occidentale. [Observations](bibliographie.md#r27) · [Simulation](bibliographie.md#r55) |
| Jesusita, Californie · 5–9 mai 2009 | [AprJEIBKALM](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AprJEIBKALM) | `8729ac910ffffff_82012802cc00` | 79 centres dans le contour MTBS *Jesusita* du 5 à 21 h 43 au 9 à 10 h 16 UTC. [Périmètre MTBS](https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_MTBS_01/MapServer/63/query?where=fire_id%3D%27CA3447411972520090505%27&outFields=fire_id,fire_name&returnGeometry=false&f=pjson) · [Sundowner](foehn.md) |
| Lahaina, Maui · 8 août 2023 (Hawaï) | [BdFoZIBk0vE](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=BdFoZIBk0vE) | `875d16864ffffff_8201934bc400` | 190 centres dans le contour MTBS *Lahaina* du 9 à 01 h 50 au 10 à 12 h 16 UTC. Le premier correspond au 8 à 15 h 50 HST. [Périmètre MTBS](https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_MTBS_01/MapServer/63/query?where=fire_id%3D%27HI2088015667520230808%27&outFields=fire_id,fire_name&returnGeometry=false&f=pjson) · [Ressaut](ressaut.md) |
| Freixo de Espada à Cinta · 5 août 2003 | [A5I2XYA_L7Y](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=A5I2XYA_L7Y) | `87392365dffffff_8200fcbed800` | Six centres du 5 au 7 août dans le polygone annuel ICNF 29832. Le premier se trouve à 41,1146° N, 6,7850° O. [ICNF](https://sigservices.icnf.pt/server/rest/services/BDG/areas_ardidas/MapServer/12/29832) · [Carte du rapprochement](ravin.md) |

## Panaches, courants de densité, rotation et foudre

Utiliser les points chauds pour situer la source sous le panache, puis reprendre les images visibles, les volumes radar ou les mesures en vol à l’heure étudiée. [Du panache sec au pyrocumulus](panache-pyrocu.md)

| Feu et date étudiée | Clé courte · ouvrir | Clé native | Repère pour le rejeu |
|---|---|---|---|
| Saumos, Gironde · 24 juil. 2026 | [AYTdsIBqYKA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AYTdsIBqYKA) | `87184ddb0ffffff_8201a9828000` | 6 871 détections à moins de 13 km de 44,92° N, 0,99° O du 22 au 28 juillet. Clé de destination après fusion. [Historique de la clé](instruments.md#tabula-caloris) |
| Yarnell Hill, Arizona · 30 juin 2013 | [AptiJIBRz8c](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AptiJIBRz8c) | `8729b6224ffffff_8201473f1c00` | 123 centres dans le périmètre MTBS de 05 h 49 à 21 h 20 UTC. [Périmètre officiel](https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_MTBS_01/MapServer/63/query?where=fire_id%3D%27AZ3422811279120130628%27&outFields=fire_id,fire_name&returnGeometry=false&f=pjson) · [Rafales sèches](virga.md) |
| Tara, Queensland · 25 oct. 2023 | [C-1LG4BlNc4](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C-1LG4BlNc4) | `87bed4b1bffffff_820194d73800` | 505 centres dans les 7 km autour de 27,16° S, 150,50° E, secteur du feu au nord de Tara, de 00 h 06 à 15 h 53 UTC. [Carte du secteur, fig. 1](https://doi.org/10.1002/qj.5012) · [Pluie et rafale](microburst-humide.md) |
| Rat Creek, Montana · 16 août 2007 | [AokSLIBGvhg](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AokSLIBGvhg) | `87289122cffffff_82011af86000` | Cinq centres à 09 h 21 UTC dans les 3 km autour du capteur (45,6791° N, 113,7489° O). [Mesures au front](pulsations.md) · [Coordonnées publiées](bibliographie.md#r67) |
| El Portal, Californie · juil. 2014 | [Apq2Y4BT1J8](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=Apq2Y4BT1J8) | `8729ab663ffffff_82014f527c00` | 145 détections à moins de 6 km du secteur étudié du 27 au 30 juillet. [Panache sec](bibliographie.md#r18) |
| Bald Fire, Californie · 2 août 2014 | [AoEBTYBT2eA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoEBTYBT2eA) | `87281014dffffff_82014f678000` | Premier des deux feux de l’étude sur la condensation. [Bald et Rocky](bibliographie.md#r20) |
| Rocky Fire, Californie · 30 juil. 2015 | [AoM4CIBVucc](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoM4CIBVucc) | `872833808ffffff_820156e71c00` | Second feu de la même étude, un an plus tard. |
| Pioneer Fire, Idaho · 29 août 2016 | [AogNKYBXjbw](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AogNKYBXjbw) | `872880d29ffffff_82015e36f000` | Secteur de l’ascendance mesurée en vol. [Rodriguez et al.](bibliographie.md#r23) |
| Grose Valley, Blue Mountains · 22 nov. 2006 | [C-CGE4BFWbc](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C-CGE4BFWbc) | `87be08613ffffff_82011566dc00` | Épisode australien de 2006. [Développement des colonnes](bibliographie.md#r47) |
| Langdon Mountain, Utah · 7 nov. 2019 | [ApkxgYBdvzk](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=ApkxgYBdvzk) | `872993181ffffff_820176fce400` | Brûlage dirigé étudié au radar pour la rotation et les descendances adjacentes. [Lareau et al.](bibliographie.md#r51) |
| Escalos Fundeiros et Regadas, Pedrógão Grande · 17 juin 2017 | [A5BFmoBZRTI](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=A5BFmoBZRTI) | `87390459affffff_82016514c800` | Cluster commun aux deux foyers. Leurs départs et la jonction se distinguent dans les reconstitutions. [Courant de densité](bibliographie.md#r26) · [Jonction](bibliographie.md#r34) |
| Carr Fire · 26 juil. 2018 | [AoFSE4BbVjc](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoFSE4BbVjc) | `872815213ffffff_82016d58dc00` | Secteur du vortex près de Redding, Californie. [Lareau et al.](bibliographie.md#r30) |
| Dixie Fire · 16 août 2021 | [AoFKgoBg7nY](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoFKgoBg7nY) | `872814a82ffffff_820183b9d800` | Secteur de la séquence de vortex. Passage satellite le 17 à 00 h 38 UTC. [Lareau et al.](bibliographie.md#r31) |
| East Tyers–Thompson · nuit du 7 au 8 févr. 2009 | [C-YsaIBJja4](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C-YsaIBJja4) | `87be62c68ffffff_82012636b800` | Rattachement probable au feu secondaire attribué à la foudre. Quatre centres le 7 à 15 h 51 (le 8 à 02 h 51 locales) dans un polygone sans nom, près de 37,92° S, 146,42° E. [Figure 5 de Dowdy et al.](https://doi.org/10.1002/2017JD026577) · [Polygone du Victoria](https://spatial.planning.vic.gov.au/gis/rest/services/fire_history/MapServer/0/84553) |

## Fumée et rayonnement en Californie

Kochanski et al. étudient six complexes en août 2015. Le tableau compte, pour chaque clé, les centres de pixels détectés du **16 au 23 août UTC** dans les périmètres GeoMAC regroupés par nom. South et Route partagent une clé. Pour Fork et Gasquet, les correspondances réduites à un pixel sont marginales. Pour étudier l’ombrage en un lieu donné, il faut aussi suivre le transport des fumées depuis ces sources. [Étude et figure 3](bibliographie.md#r35) · [Périmètres historiques GeoMAC](https://services.arcgis.com/AgwDJMQH12AGieWa/arcgis/rest/services/US_Historical_Fire_Perimeters_WFL1/FeatureServer/15)

| Feu et date étudiée | Clé courte · ouvrir | Clé native | Repère pour le rejeu |
|---|---|---|---|
| River | [AoAgiIBVuww](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoAgiIBVuww) | `872802088ffffff_820156ec3000` | 1 660 centres de pixels dans le périmètre. |
| South et Route | [AoAhBIBVuww](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoAhBIBVuww) | `872802104ffffff_820156ec3000` | 664 dans South et 692 dans Route. |
| Fork | [AoAtgYBVu9g](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoAtgYBVu9g) | `872802d81ffffff_820156ef6000` | 460 centres de pixels dans le périmètre. |
| Fork | [AoAtHIBVu-8](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoAtHIBVu-8) | `872802d1cffffff_820156efbc00` | 1 centre de pixel dans le périmètre. |
| Mad River | [AoAtZoBVu0c](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoAtZoBVu0c) | `872802d66ffffff_820156ed1c00` | 1 069 centres de pixels dans le périmètre. |
| Gasquet | [AoHAK4BVzls](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoHAK4BVzls) | `87281c02bffffff_820157396c00` | 407 centres de pixels dans le périmètre. |
| Gasquet | [AoHI1YBV0Gc](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoHI1YBV0Gc) | `87281c8d5ffffff_820157419c00` | 280 centres de pixels dans le périmètre. |
| Gasquet | [AoHKsIBVzGg](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoHKsIBVzGg) | `87281cab0ffffff_82015731a000` | 244 centres de pixels dans le périmètre. |
| Gasquet | [AoHI1IBVvJw](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoHI1IBVvJw) | `87281c8d4ffffff_820156f27000` | 174 centres de pixels dans le périmètre. |
| Gasquet | [AoHIxoBVxII](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoHIxoBVxII) | `87281c8c6ffffff_820157120800` | 73 centres de pixels dans le périmètre. |
| Gasquet | [AoHIwYBVyxs](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoHIwYBVyxs) | `87281c8c1ffffff_8201572c6c00` | 1 centre de pixel dans le périmètre. |

## Feux sans clé attribuée

| Feu | Résultat de la recherche |
|---|---|
| Mack Lake, Michigan · 5 mai 1980 | Feu antérieur à la couverture THERRA, qui débute en novembre 2000. [Rouleaux horizontaux observés](rouleaux-feu.md) |
| North Fork Fire, Yellowstone · sept. 1988 | L’archive THERRA v1 commence en novembre 2000. Le rejeu utilise les périmètres journaliers du North Fork Fire. [Rejeu et données du feu](blocage.md) |
| Hall’s Valley, Californie · 7 oct. 2008 | Aucun centre de pixel les 7 et 8 octobre UTC dans un rayon de 6 km autour de 37,34° N, 121,71° O. Le tourbillon sur ce petit brûlage a été documenté au sol. [Seto et Clements](bibliographie.md#r11) |
| FireFlux I et II, Texas · 23 févr. 2006 et 30 janv. 2013 | Aucun centre de pixel dans un rayon de 2 km autour de 29,388° N, 95,042° O, le jour de chaque brûlage et le lendemain UTC. [FireFlux I](bibliographie.md#r16) · [FireFlux II](bibliographie.md#r15) |
| Vazzio, Corse · 16 oct. 2007 | Aucun centre de pixel dans un rayon de 4 km autour de 41,94° N, 8,79° E le jour du feu et le lendemain UTC. [Cas simulé](bibliographie.md#r37) |
| Favone, Corse · 8 juil. 2009 | Même recherche autour de 41,77° N, 9,40° E, avec le même résultat. [Cas simulé](bibliographie.md#r37) |

Un petit feu peut brûler entre deux passages ou sous couvert nuageux. Ces recherches sans correspondance décrivent l’échantillonnage du secteur. Pour les études de fréquence portant sur une région entière, la référence reste la publication et son échantillon de feux. [Bibliographie du cours](bibliographie.md)

[Radiosondages des cas étudiés](radiosondages.md)
