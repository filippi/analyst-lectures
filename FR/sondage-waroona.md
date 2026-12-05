# Waroona · radiosondage

**Rafale à wagerup.** Repère du rejeu le **06/01/2016 à 10 h 54 UTC**. Le profil de **PERTH AIRPORT, Australia** (OMM 94610, 20 m d’altitude) est à **101 km** du point étudié. Son cycle nominal est daté du **06/01 à 00 h 00 UTC**, soit **10 h 54** avant le repère.

![Diagramme thermodynamique et hodographe de PERTH AIRPORT, Australia](../assets/sondages/diagrammes/94610-201601060000.png)

## Analyse du profil

La parcelle de surface atteint la saturation à **619 m** au-dessus de la station. Elle dispose de **418 J/kg de CAPE**, avec une **CIN de -408 J/kg** avant la convection libre.

À la station, la température dépasse le point de rosée de **4,9 °C** au premier niveau. Sur les trois premiers kilomètres, la température virtuelle baisse en moyenne de **5,5 °C/km**. Dans cet environnement, la descente saturée du calcul libère **1255 J/kg**. Pour en tirer une conséquence au front, il faut localiser des précipitations ou une virga en amont.

Comparer le potentiel de refroidissement en descente à l’existence de précipitations et à l’arrivée au sol d’un écoulement divergent.

À 101 km, contrôler le régime de vent, l’altitude et la position des limites de masse d’air entre les deux sites avant de transposer les basses couches.

| Parcelle | CAPE (J/kg) | CIN (J/kg) | LCL (m) | LFC (m) | Équilibre (m) |
|---|---:|---:|---:|---:|---:|
| Surface | 418 | -408 | 619 | 4902 | 11235 |
| Mélangée · 100 hPa | 57 | -575 | 1007 | 7500 | 10069 |
| Plus instable · 300 hPa | 517 | -167 | 2330 | 4902 | 11374 |

**Descente et mélange.** DCAPE **1255 J/kg**. Gradient moyen 0–3 km **5,5 °C/km**. Eau précipitable du sol à 300 hPa **26,1 mm**. Une rafale au sol exige des observations de surface et une source d’air descendant.

| Cisaillement vectoriel | 0–1 km | 0–3 km | 0–6 km | 0–8 km |
|---|---:|---:|---:|---:|
| Module (m/s) | 6,2 | 6,2 | 4,2 | 8,8 |

Les hauteurs sont relatives au premier niveau mesuré de la station. Le calcul retient 140 niveaux de température, jusqu’à 9 hPa. Dernier point de rosée exploité à 9 hPa. Les valeurs « n.d. » signalent une grandeur non diagnostiquée.

[Bulletin source · University of Wyoming](https://weather.uwyo.edu/wsgi/sounding?datetime=2016-01-06+00%3A00%3A00&id=94610&type=TEXT%3ALIST&src=FM35) · [Niveaux du profil en CSV](../assets/sondages/profils/94610-201601060000.csv) · [Diagramme en pleine résolution](../assets/sondages/diagrammes/94610-201601060000.png) · [Lecture guidée de l’émagramme](lire-emagramme.md) · [Méthode SHARPpy et autres cas](radiosondages.md)

[Descendances et écoulement sortant d’une cellule issue du feu](sortie-pyroconvective.md)
