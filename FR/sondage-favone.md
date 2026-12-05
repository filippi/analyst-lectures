# Favone · radiosondage

**Cas corse de couplage feu–atmosphère.** Repère du rejeu le **08/07/2009 à 12 h 00 UTC**. Le profil de **AJACCIO, France** (OMM 07761, 9 m d’altitude) est à **52 km** du point étudié. Son cycle nominal est daté du **08/07 à 12 h 00 UTC**, soit **0 h 00** avant le repère.

![Diagramme thermodynamique et hodographe de AJACCIO, France](../assets/sondages/diagrammes/07761-200907081200.png)

## Analyse du profil

La parcelle de surface présente **0 J/kg de CAPE** sur ce profil. Le calcul ne dégage pas de couche exploitable de convection libre pour cette parcelle. La CIN reste indéterminée.

À la station, la température dépasse le point de rosée de **13,0 °C** au premier niveau. Sur les trois premiers kilomètres, la température virtuelle baisse en moyenne de **7,7 °C/km**. Dans cet environnement, la descente saturée du calcul libère **491 J/kg**. Pour en tirer une conséquence au front, il faut localiser des précipitations ou une virga en amont.

Employer le profil comme contrôle régional pour la simulation. Les écoulements près de la flamme demandent la résolution du relief et du couplage.

| Parcelle | CAPE (J/kg) | CIN (J/kg) | LCL (m) | LFC (m) | Équilibre (m) |
|---|---:|---:|---:|---:|---:|
| Surface | 0 | n.d. | 1628 | n.d. | n.d. |
| Mélangée · 100 hPa | 0 | n.d. | 1677 | n.d. | n.d. |
| Plus instable · 300 hPa | 0 | n.d. | 1628 | n.d. | n.d. |

**Descente et mélange.** DCAPE **491 J/kg**. Gradient moyen 0–3 km **7,7 °C/km**. Eau précipitable du sol à 300 hPa **n.d. mm**. Une rafale au sol exige des observations de surface et une source d’air descendant.

| Cisaillement vectoriel | 0–1 km | 0–3 km | 0–6 km | 0–8 km |
|---|---:|---:|---:|---:|
| Module (m/s) | 8,2 | 18,0 | 21,0 | 16,0 |

Les hauteurs sont relatives au premier niveau mesuré de la station. Le calcul retient 32 niveaux de température, jusqu’à 146 hPa. Dernier point de rosée exploité à 306 hPa. Les valeurs « n.d. » signalent une grandeur non diagnostiquée.

[Bulletin source · University of Wyoming](https://weather.uwyo.edu/wsgi/sounding?datetime=2009-07-08+12%3A00%3A00&id=07761&type=TEXT%3ALIST&src=FM35) · [Niveaux du profil en CSV](../assets/sondages/profils/07761-200907081200.csv) · [Diagramme en pleine résolution](../assets/sondages/diagrammes/07761-200907081200.png) · [Lecture guidée de l’émagramme](lire-emagramme.md) · [Méthode SHARPpy et autres cas](radiosondages.md)

[Prévoir l’évolution d’un feu](prevision.md)
