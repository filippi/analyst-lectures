# Vazzio · radiosondage

**Cas corse de couplage feu–atmosphère.** Repère du rejeu le **16/10/2007 à 12 h 00 UTC**. Le profil de **AJACCIO, France** (OMM 07761, 9 m d’altitude) est à **3 km** du point étudié. Son cycle nominal est daté du **16/10 à 12 h 00 UTC**, soit **0 h 00** avant le repère.

![Diagramme thermodynamique et hodographe de AJACCIO, France](../assets/sondages/diagrammes/07761-200710161200.png)

## Analyse du profil

La parcelle de surface atteint la saturation à **1129 m** au-dessus de la station. Elle dispose de **15 J/kg de CAPE**, avec une **CIN de -125 J/kg** avant la convection libre.

À la station, la température dépasse le point de rosée de **9,0 °C** au premier niveau. Sur les trois premiers kilomètres, la température virtuelle baisse en moyenne de **6,8 °C/km**. Dans cet environnement, la descente saturée du calcul libère **675 J/kg**. Pour en tirer une conséquence au front, il faut localiser des précipitations ou une virga en amont.

Employer le profil comme contrôle régional pour la simulation. Les écoulements près de la flamme demandent la résolution du relief et du couplage.

| Parcelle | CAPE (J/kg) | CIN (J/kg) | LCL (m) | LFC (m) | Équilibre (m) |
|---|---:|---:|---:|---:|---:|
| Surface | 15 | -125 | 1129 | 1129 | 1677 |
| Mélangée · 100 hPa | 0 | n.d. | 1554 | n.d. | n.d. |
| Plus instable · 300 hPa | 15 | -125 | 1129 | 1129 | 1677 |

**Descente et mélange.** DCAPE **675 J/kg**. Gradient moyen 0–3 km **6,8 °C/km**. Eau précipitable du sol à 300 hPa **n.d. mm**. Une rafale au sol exige des observations de surface et une source d’air descendant.

| Cisaillement vectoriel | 0–1 km | 0–3 km | 0–6 km | 0–8 km |
|---|---:|---:|---:|---:|
| Module (m/s) | 5,6 | 3,8 | 4,3 | 8,4 |

Les hauteurs sont relatives au premier niveau mesuré de la station. Le calcul retient 50 niveaux de température, jusqu’à 22 hPa. Dernier point de rosée exploité à 318 hPa. Les valeurs « n.d. » signalent une grandeur non diagnostiquée.

[Bulletin source · University of Wyoming](https://weather.uwyo.edu/wsgi/sounding?datetime=2007-10-16+12%3A00%3A00&id=07761&type=TEXT%3ALIST&src=FM35) · [Niveaux du profil en CSV](../assets/sondages/profils/07761-200710161200.csv) · [Diagramme en pleine résolution](../assets/sondages/diagrammes/07761-200710161200.png) · [Lecture guidée de l’émagramme](lire-emagramme.md) · [Méthode SHARPpy et autres cas](radiosondages.md)

[Prévoir l’évolution d’un feu](prevision.md)
