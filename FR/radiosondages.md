# Radiosondages observés des feux étudiés

Choisir un cas pour ouvrir le diagramme thermodynamique, l’hodographe et l’interprétation du profil. La distance est mesurée entre le site de lâcher et le point du rejeu. Le délai relie l’heure du lâcher (Météo-France) ou du cycle nominal (archives internationales) à un repère d’analyse en UTC. Plusieurs foyers et plusieurs phénomènes peuvent partager une ascension.

[Apprendre à lire le diagramme, du premier point jusqu’à la CAPE](lire-emagramme.md). Le film permet aussi de reprendre directement la [lecture d’une descente sous virga](lire-emagramme.md#descente).

## Lire les tracés et les parcelles

La courbe rouge donne la température, la bleue le point de rosée. Les obliques droites sont les isothermes, les courbes ocre les adiabatiques sèches et les pointillés pâles des pseudo-adiabatiques saturées. La courbe noire en tirets suit l’ascension de la parcelle de surface en température virtuelle. Les plages colorées repèrent des écarts de flottabilité positive au-dessus du LFC et négative en dessous. Les aires affichées sur l’axe de pression servent à repérer les couches. SHARPpy intègre numériquement l’énergie. La courbe violette représente la descente saturée retenue pour la DCAPE.

- **CAPE et CIN (J/kg).** Comparer la parcelle de surface (SB), la moyenne des 100 premiers hPa (ML) et la plus instable des 300 premiers hPa (MU). Quand une parcelle ne dégage pas de convection libre ou que sa CAPE est inférieure à 1 J/kg, la CIN est affichée « n.d. ». Une bulle chauffée par le feu suit une autre trajectoire.
- **LCL, LFC et EL (m).** Niveau de condensation par soulèvement, niveau de convection libre et niveau d’équilibre, comptés au-dessus du premier niveau de la station. Chacun dépend de la parcelle choisie.
- **DCAPE (J/kg).** SHARPpy cherche une couche de 100 hPa de température potentielle équivalente moyenne minimale dans les basses couches, puis abaisse une parcelle à saturation depuis son centre. L’évaporation et l’alimentation réelle de la descendance conditionnent la rafale observée.
- **Couche limite et vent.** Lire ensemble le gradient de température virtuelle 0–3 km, la profondeur des couches sèches et l’hodographe. Les cisaillements sont les modules de la différence des vecteurs vent aux deux extrémités, en m/s. La hauteur de la base du panache et la divergence au sol se vérifient par d’autres instruments.

[Documentation du moteur SHARPpy](https://sharppy.github.io/SHARPpy/sharppy.sharptab.html) · [Article sur SHARPpy](https://doi.org/10.1175/BAMS-D-15-00309.1)

## Sélection et reproduction

La recherche utilise l’inventaire NOAA IGRA, le cycle 00 ou 12 UTC précédant le repère, puis le cycle précédent si nécessaire, avec sept stations candidates dans un rayon de 500 km. Pour Pedrógão Grande, la station de Lisbonne est celle de l’étude de Pinto et al. Les trois journées de Saumos utilisent les montées de Bordeaux-Mérignac. Le 25, la montée officielle de 11 h 15 UTC est partielle. Une seconde figure prolonge le même vol avec la télémétrie SondeHub et chiffre la sensibilité à l’humidité manquante. Chaque page indique le plafond des mesures. Un ballon dérive, traverse les couches successivement et peut se trouver de l’autre côté d’une crête, d’un front ou d’une côte.

Les fichiers CSV conservent les niveaux archivés, avec les vents en m/s. Le calcul utilise les niveaux croissants en altitude, décroissants en pression. Pour les profils de plus de 400 niveaux thermiques, il conserve un niveau après chaque montée de plus de 40 m. Les directions de vent sont interpolées en composantes, entre mesures séparées d’au plus 1 500 m. Au-dessus du dernier point de rosée, SHARPpy emploie la température mesurée pour approcher la température virtuelle de l’environnement. Pour IGRA, les hauteurs manquantes sont interpolées en logarithme de pression entre niveaux géopotentiels renseignés. Les valeurs d’énergie de la montée partielle de Saumos sont masquées. Un LFC ou un EL indéterminé reste indiqué comme tel. La colonne d’eau s’arrête à 300 hPa.

[Inventaire NOAA IGRA](https://www.ncei.noaa.gov/pub/data/igra/igra2-station-list.txt) · [Archives de l’Université du Wyoming](https://weather.uwyo.edu/upperair/sounding.shtml) · [Étude de Pedrógão Grande](https://doi.org/10.3390/atmos13030414) · [Repères et coordonnées](../assets/sondages/cas.csv) · [Provenance de chaque lâcher](../assets/sondages/inventaire.json) · [Diagnostics numériques](../assets/sondages/diagnostics.json) · [Collecte](https://github.com/filippi/analyst-lectures/blob/main/scripts/collecte_sondages.py) · [Calcul SHARPpy et tracé](https://github.com/filippi/analyst-lectures/blob/main/animations/sondages.py)

## Profils par cas

52 séquences, 44 ascensions distinctes.

| Cas | Date du repère (UTC) | Station | Distance (km) | Délai |
|---|---|---|---:|---:|
| [Airport Fire](sondage-airport.md) | 2024-09-10 | SAN DIEGO/MIRAMAR,  NAS, CA., USA | 103 | 6 h 30 |
| [Bald Fire](sondage-bald.md) | 2014-08-02 | RENO, NV., USA | 199 | 10 h 00 |
| [Camp Fire (Concow et Paradise)](sondage-camp.md) | 2018-11-08 | RENO, NV., USA | 150 | 4 h 30 |
| [Camp Fire (jet du soir)](sondage-camp-jet.md) | 2018-11-09 | RENO, NV., USA | 150 | 3 h 40 |
| [Camp Fire (retour de la pluie)](sondage-camp-pluie.md) | 2018-11-21 | RENO, NV., USA | 157 | 6 h 00 |
| [Carr Fire](sondage-carr.md) | 2018-07-27 | MEDFORD/MEDFORD-JACKSON COUNTY, OR., USA | 198 | 2 h 36 |
| [Chatoura](sondage-chatoura.md) | 2010-08-06 | RYAZAN', Russian Federation (in Europe) | 103 | 0 h 00 |
| [Chatoura (rupture du blocage)](sondage-chatoura-fin.md) | 2010-08-18 | RYAZAN', Russian Federation (in Europe) | 103 | 6 h 00 |
| [Devil Fire](sondage-devil.md) | 2003-08-29 | OAKLAND/METROP. OAKLAND INT., CA., USA | 62 | 8 h 00 |
| [Dixie Fire](sondage-dixie.md) | 2021-08-17 | RENO, NV., USA | 118 | 0 h 00 |
| [Double Trouble](sondage-double-trouble.md) | 2002-06-02 | UPTON, NY., USA | 156 | 5 h 25 |
| [D’Estrées Bay](sondage-destrees.md) | 2007-12-08 | ADELAIDE AIRPORT, Australia | 140 | 5 h 00 |
| [East Tyers–Thompson](sondage-east-tyers.md) | 2009-02-07 | MELBOURNE AIRPORT, Australia | 141 | 7 h 00 |
| [El Portal](sondage-el-portal.md) | 2014-07-28 | RENO, NV., USA | 205 | 10 h 55 |
| [Escalos Fundeiros et Regadas](sondage-pedrogao.md) | 2017-06-17 | Lisboa / Portela | 157 | 6 h 32 |
| [Favone](sondage-favone.md) | 2009-07-08 | AJACCIO, France | 52 | 0 h 00 |
| [FireFlux I](sondage-fireflux1.md) | 2006-02-23 | LAKE CHARLES/MUN.,  LA., USA | 194 | 6 h 00 |
| [FireFlux II](sondage-fireflux2.md) | 2013-01-30 | LAKE CHARLES/MUN.,  LA., USA | 194 | 6 h 00 |
| [Fork Complex](sondage-fork.md) | 2015-08-19 | MEDFORD/MEDFORD-JACKSON COUNTY, OR., USA | 210 | 9 h 00 |
| [Freixo de Espada à Cinta](sondage-freixo.md) | 2003-08-05 | MADRID/BARAJAS | 279 | 3 h 00 |
| [Gambelas (Faro)](sondage-gambelas.md) | 2022-07-13 | LISBOA, Portugal | 216 | 3 h 00 |
| [Gasquet Complex](sondage-gasquet.md) | 2015-08-19 | MEDFORD/MEDFORD-JACKSON COUNTY, OR., USA | 105 | 9 h 00 |
| [Grose Valley](sondage-grose.md) | 2006-11-22 | WILLIAMTOWN RAAF, Australia | 164 | 5 h 00 |
| [Hall’s Valley](sondage-halls.md) | 2008-10-07 | OAKLAND/METROP. OAKLAND INT., CA., USA | 62 | 7 h 44 |
| [Howardwick](sondage-howardwick.md) | 2006-01-01 | AMARILLO/INTL., TX., USA | 75 | 8 h 00 |
| [Jesusita](sondage-jesusita.md) | 2009-05-08 | SAN DIEGO/MIRAMAR,  NAS, CA., USA | 302 | 3 h 00 |
| [Kilmore East](sondage-kilmore.md) | 2009-02-07 | MELBOURNE AIRPORT, Australia | 41 | 6 h 00 |
| [Lahaina](sondage-lahaina.md) | 2023-08-09 | HILO, HI, ISLANDS IN THE PACIFIC OCEAN NORTH OF THE EQUATOR | 213 | 1 h 50 |
| [Langdon Mountain](sondage-langdon.md) | 2019-11-07 | SALT LAKE CITY/INTNL UT., USA | 258 | 9 h 00 |
| [Lubbock (station de référence)](sondage-lubbock.md) | 2006-01-01 | AMARILLO/INTL., TX., USA | 175 | 6 h 00 |
| [Mack Lake](sondage-mack.md) | 1980-05-05 | FLINT BISHOP AP | 194 | 6 h 00 |
| [Mad River Complex](sondage-mad-river.md) | 2015-08-19 | MEDFORD/MEDFORD-JACKSON COUNTY, OR., USA | 230 | 9 h 00 |
| [North Fork (Yellowstone)](sondage-north-fork.md) | 1988-09-07 | LANDER HUNT FLD AP | 249 | 9 h 00 |
| [North Fork (retour des précipitations)](sondage-north-fork-pluie.md) | 1988-09-11 | LANDER HUNT FLD AP | 286 | 3 h 00 |
| [Osaka (référence météorologique)](sondage-osaka.md) | 2014-09-10 | SHIONOMISAKI, JAPAN | 151 | 2 h 10 |
| [Pioneer Fire](sondage-pioneer.md) | 2016-08-29 | BOISE/MUN., ID., USA | 67 | 11 h 00 |
| [Rat Creek](sondage-rat-creek.md) | 2007-08-16 | GREAT FALLS, MT., USA | 268 | 9 h 00 |
| [River Complex](sondage-river.md) | 2015-08-19 | MEDFORD/MEDFORD-JACKSON COUNTY, OR., USA | 166 | 9 h 00 |
| [Rocky Fire](sondage-rocky.md) | 2015-07-30 | OAKLAND/METROP. OAKLAND INT., CA., USA | 131 | 10 h 00 |
| [Rognac](sondage-rognac.md) | 2016-08-10 | NIMES-COURBESSAC | 79 | 3 h 00 |
| [Route Complex](sondage-route.md) | 2015-08-19 | MEDFORD/MEDFORD-JACKSON COUNTY, OR., USA | 205 | 9 h 00 |
| [Saumos (24 juillet)](sondage-saumos-24.md) | 2026-07-24 | BORDEAUX-MERIGNAC | 26 | 4 h 44 |
| [Saumos (25 juillet)](sondage-saumos-25.md) | 2026-07-25 | BORDEAUX-MERIGNAC | 26 | 5 h 44 |
| [Saumos (26 juillet)](sondage-saumos-26.md) | 2026-07-26 | BORDEAUX-MERIGNAC | 26 | 4 h 44 |
| [Saumos (nuit précédant le 25 juillet)](sondage-saumos-25-nuit.md) | 2026-07-25 | BORDEAUX-MERIGNAC | 26 | 1 h 44 |
| [Shamrock](sondage-shamrock.md) | 2006-01-01 | AMARILLO/INTL., TX., USA | 132 | 8 h 00 |
| [South Complex](sondage-south.md) | 2015-08-19 | MEDFORD/MEDFORD-JACKSON COUNTY, OR., USA | 193 | 9 h 00 |
| [Tara](sondage-tara.md) | 2023-10-25 | BRISBANE AERO, Australia | 261 | 10 h 00 |
| [Vazzio](sondage-vazzio.md) | 2007-10-16 | AJACCIO, France | 3 | 0 h 00 |
| [Waroona](sondage-waroona.md) | 2016-01-06 | PERTH AIRPORT, Australia | 101 | 10 h 54 |
| [Waroona (Yarloop)](sondage-waroona-7.md) | 2016-01-07 | PERTH AIRPORT, Australia | 114 | 11 h 30 |
| [Yarnell Hill](sondage-yarnell.md) | 2013-06-30 | WFO PHOENIX, AZ., USA | 115 | 11 h 40 |
