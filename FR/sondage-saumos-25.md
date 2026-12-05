# Saumos (25 juillet) · radiosondage

**Séquence convective du soir.** Repère du rejeu le **25/07/2026 à 17 h 00 UTC**. Le profil de **BORDEAUX-MERIGNAC** (OMM 07510, 47 m d’altitude) est à **26 km** du point étudié. Son lâcher observé est daté du **25/07 à 11 h 15 UTC**, soit **5 h 44** avant le repère.

![Diagramme thermodynamique et hodographe de BORDEAUX-MERIGNAC](../assets/sondages/diagrammes/07510-202607251115.png)

## Analyse du profil

La montée diffusée s’arrête à **724 hPa**, à 2 822 m d’altitude. Son LCL de surface vaut **363 m** au-dessus de la station. La profondeur observée laisse les énergies intégrées et la convection profonde indéterminées. Le bloc de 13 h 19 UTC correspond au début de la descente du même ballon. [Profil profond de la nuit précédente](sondage-saumos-25-nuit.md) · [Télémétrie du vol](https://history.sondehub.org/launchsites/07510/2026/07/25/310-2-01868.json)

Comparer les couches sèches et humides à la hauteur du panache. Le LCL de l’air ambiant est un repère distinct de la base réelle du nuage issu du feu.

| Parcelle | CAPE (J/kg) | CIN (J/kg) | LCL (m) | LFC (m) | Équilibre (m) |
|---|---:|---:|---:|---:|---:|
| Surface | n.d. | n.d. | 363 | n.d. | n.d. |
| Mélangée · 100 hPa | n.d. | n.d. | 878 | n.d. | n.d. |
| Plus instable · 300 hPa | n.d. | n.d. | n.d. | n.d. | n.d. |

**Descente et mélange.** DCAPE **n.d. J/kg**. Gradient moyen 0–3 km **n.d. °C/km**. Eau précipitable du sol à 300 hPa **n.d. mm**. Une rafale au sol exige des observations de surface et une source d’air descendant.

| Cisaillement vectoriel | 0–1 km | 0–3 km | 0–6 km | 0–8 km |
|---|---:|---:|---:|---:|
| Module (m/s) | 2,5 | n.d. | n.d. | n.d. |

Les hauteurs sont relatives au premier niveau mesuré de la station. Le calcul retient 391 niveaux de température, jusqu’à 724 hPa. Dernier point de rosée exploité à 724 hPa. Les valeurs « n.d. » signalent une grandeur non diagnostiquée.

## Même ballon · montée prolongée par télémétrie

Les trames publiques de la sonde M20 **310-2-01868** permettent de prolonger la montée officielle au-dessus de 2 822 m. Les relais d’une même trame sont regroupés puis les mesures sont résumées par médiane dans des tranches de 10 hPa, jusqu’à environ 170 hPa. Dans la lacune d’humidité entre environ 2,8 et 4,1 km, le diagramme utilise une HR interpolée en logarithme de pression. La sensibilité ci-dessous porte uniquement sur cette lacune. Les hauteurs passent de l’altitude géopotentielle de Météo-France à l’altitude GPS en télémétrie.

![Même montée complétée par télémétrie ; humidité interpolée dans la lacune](../assets/sondages/diagrammes/07510-202607251115-telemetrie.png)

| Hypothèse d’humidité dans la lacune | CAPE de surface (J/kg) | CIN de surface (J/kg) | DCAPE (J/kg) |
|---|---:|---:|---:|
| Interpolation en log(p) | 1537 | -30 | 419 |
| HR de 40 % | 1563 | -30 | 817 |
| HR de 100 % | 1537 | -30 | 419 |

Ce test montre la part du diagnostic qui dépend de l’humidité supposée. Les trois lignes décrivent la même ascension. [Trames SondeHub](https://history.sondehub.org/serial/310-2-01868.json.gz) · [Données de la partie haute et nombre de trames](../assets/sondages/saumos-telemetrie.csv) · [Réduction des trames](https://github.com/filippi/analyst-lectures/blob/main/scripts/telemetrie_saumos.py)

[Bulletin source · Météo-France](https://meteofrance.s3.sbg.io.cloud.ovh.net/data/OBS/RS/2026/07/25/07510.2026072512.json) · [Niveaux du profil en CSV](../assets/sondages/profils/07510-202607251115.csv) · [Diagramme en pleine résolution](../assets/sondages/diagrammes/07510-202607251115.png) · [Lecture guidée de l’émagramme](lire-emagramme.md) · [Méthode SHARPpy et autres cas](radiosondages.md)

[Du panache sec au pyrocumulus](panache-pyrocu.md)
