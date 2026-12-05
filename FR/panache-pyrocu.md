# Du panache sec au pyrocumulus

Au-dessus d’un feu, la fumée rend l’ascendance visible bien avant qu’un nuage se forme. Pour l’analyste, la question est de savoir si une partie de l’air qui monte atteint la saturation et où apparaissent les premières gouttelettes. Trois étapes permettent de passer d’une hypothèse sur le profil atmosphérique à un diagnostic sur le feu.

Ce rejeu de Saumos accompagne deux fiches du catalogue. [Panache sec et entraînement](panache-sec.md) · [Condensation et pyrocumulus](pyrocumulus.md)

## Avant · Jusqu’où la colonne peut-elle monter ?

**Panache sec.** Le feu réchauffe l’air. À pression comparable, le mélange chaud est moins dense que l’air environnant et s’élève par flottabilité. « Sec » décrit ici son état **sous-saturé**. Il contient de la vapeur d’eau et des particules de fumée. En montant, il se détend, se refroidit et incorpore de l’air extérieur. Une couche stable peut freiner sa montée. Le vent peut l’incliner et favoriser sa dilution. Une colonne haute et turbulente peut donc rester sèche. Elle peut déjà soulever des brandons. [Lareau et Clements, 2017](bibliographie.md#r18) · [Moisseeva et Stull, 2021](bibliographie.md#r19)

**Passage au pyroCu.** Si le mélange reste assez flottant pour monter jusqu’à la saturation, sa température rejoint son point de rosée. Une partie de la vapeur se condense en gouttelettes. Des bourgeonnements nuageux peuvent se développer au-dessus de la fumée. La condensation libère de la chaleur latente et ralentit le refroidissement du mélange ascendant. La suite dépend de l’alimentation du panache, du cisaillement, de la stabilité et de l’humidité de l’air qu’il incorpore. Un pyroCu peut rester peu profond ou se dissiper. [Étude des feux Bald et Rocky](bibliographie.md#r20) · [Rôle de l’humidité](bibliographie.md#r45) · [Définition de *flammagenitus*, OMM](https://cloudatlas.wmo.int/en/flammagenitus.html)

Sur un radiosondage, repérer d’abord les couches sèches, humides et stables ainsi que le vent avec l’altitude. Le LCL est le niveau de condensation calculé pour une parcelle donnée soulevée depuis son niveau initial. Sur les feux Bald et Rocky, le niveau de condensation convective (CCL) estimait mieux la base nuageuse observée que le LCL de surface. Les deux restent des repères environnementaux. Le mélange qui monte au-dessus du feu a sa propre température et sa propre humidité. [Lareau et Clements, 2016](bibliographie.md#r20)

**THERRA** · [El Portal, panache sec · Apq2Y4BT1J8](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=Apq2Y4BT1J8) · [Bald, 2014 · AoEBTYBT2eA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoEBTYBT2eA) · [Rocky, 2015 · AoM4CIBVucc](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoM4CIBVucc).

## Animation · Suivre la même ascendance

<video controls playsinline preload="none" poster="../assets/figures/panache_pyrocu.png" src="../assets/figures/panache_pyrocu.mp4" aria-label="Coupe animée du panache sec et des premières gouttelettes au niveau où la température rejoint le point de rosée"></video>

**À gauche**, la fumée grise matérialise la montée au-dessus du foyer. **À droite**, le trait ocre suit la température *T* du mélange ascendant et les tirets bleus son point de rosée *Td*. Au premier arrêt, les deux courbes sont encore écartées. Si l’ascendance s’arrêtait là, le panache resterait sec. À leur rencontre, la ligne horizontale repère la base du condensat. Au-dessus, le trait vert suit l’ascendance saturée et un cumulus se dessine. [Figure fixe](../assets/figures/panache_pyrocu.png) · [Vidéo MP4](../assets/figures/panache_pyrocu.mp4) · [Scène Python](https://github.com/filippi/analyst-lectures/blob/main/animations/panache_pyrocu.py)

Ce schéma idéalise une parcelle. Au départ, *T* vaut 34 °C et *Td* 14 °C. Les diminutions imposées sont de 9,8 et 1,8 °C/km en phase sèche. L’écart de 20 °C se ferme donc à **2,5 km au-dessus de la source dans cet exemple**. Après saturation, on utilise une pente illustrative de 5,8 °C/km. L’entraînement et le cisaillement, variables en conditions réelles, ne sont pas calculés. Le sondage de Bordeaux-Mérignac utilisé pour le cas de Saumos est présenté plus bas.

## Pendant · Que regarder, dans quel ordre ?

| Question | Instrument et lecture | Décision possible |
|---|---|---|
| Le profil rend-il la condensation accessible ? | **Radiosondage** en amont et profil de prévision près du feu. Comparer les heures, les couches sèches, le vent et les niveaux de condensation estimés. | Retenir une montée sèche et, si la colonne monte assez haut, un scénario de pyroCu. Le ballon s’éloigne du point de lâcher pendant sa montée. |
| Le nuage naît-il dans la colonne ? | **Œil, photos ou vidéo horodatées et orientées.** Suivre sur plusieurs images un bourgeonnement aux contours nets qui se renouvelle au sommet de la fumée. Un second angle aide à écarter un cumulus ordinaire situé à l’arrière-plan. | Un développement nuageux relié au foyer dans le temps et dans l’espace étaye le passage au pyroCu. Une tête de fumée claire ou arrondie, seule, reste ambiguë. |
| Le sommet évolue-t-il avec le foyer ? | **Satellite géostationnaire.** Animer le visible le jour, comparer texture et déplacement avec les nuages voisins, puis examiner l’évolution de la température de brillance infrarouge. Replacer le sommet par rapport au foyer en tenant compte de la parallaxe. | La continuité sur plusieurs images renforce l’attribution. Une détection thermique localise l’activité du feu. Une unique vue polaire détaille la forme mais laisse ouverte l’heure de début. |
| La colonne s’élève-t-elle aussi dans les volumes radar ? | **Radar multi-élévations.** Suivre l’extension et la trajectoire des échos au-dessus du feu. Cendres et débris peuvent dominer le signal alors que de petites gouttelettes viennent de se former. | Le radar renseigne sur la structure verticale. L’écho le plus haut ou une faible corrélation polarimétrique ne suffit pas à identifier la première condensation. |
| Quel effet atteint la lisière ? | **Stations, observations de terrain et contours successifs.** Comparer le vent et le déplacement du front avant et après le signal nuageux, secteur par secteur. | Documenter séparément une bascule, une accélération ou une saute. La seule apparition du pyroCu ne permet d’attribuer ni rafale descendante, ni saut de feu, ni orage. |

[Chapitre sur les instruments](instruments.md) · [Observations d’une colonne et de ses descendances](bibliographie.md#r51)

## Après · Rejouer Saumos le 24 juillet 2026

Ouvrir le cluster de Saumos [AYTdsIBqYKA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AYTdsIBqYKA) et sélectionner le 24 juillet. Les points chauds situent le foyer à comparer au sondage de Mérignac et aux images de la colonne.

**1. Possible, d’après l’atmosphère ambiante.** Le ballon de Bordeaux-Mérignac est lâché à **11 h 15 UTC, soit 13 h 15 locales**. Entre 1 000 et 1 250 m d’altitude, l’écart médian *T − Td* atteint **40,4 °C** sur 22 niveaux. Il se réduit à **11,6 °C** entre 2 750 et 3 000 m sur 24 niveaux. Une colonne qui incorpore l’air de la première couche peut se diluer fortement. L’air de la seconde couche est plus proche de la saturation. Restent ouvertes la puissance de l’ascendance, la quantité d’air entraîné et la hauteur effectivement atteinte. C’est une lecture rétrospective du profil disponible ce jour-là. [Montée originale, Météo-France, station OMM 07510, cycle nominal de 12 UTC](https://meteofrance.s3.sbg.io.cloud.ovh.net/data/OBS/RS/2026/07/24/07510.2026072412.json)

![Sondage de Mérignac. Entre 1 et 1,5 km les deux courbes s’écartent fortement, puis elles se rapprochent vers 3 km.](../assets/saumos/merignac-20260724.svg)

**Lecture du profil observé.** Ici les courbes décrivent **l’air traversé par le ballon**. L’altitude est géopotentielle, rapportée au niveau de la mer. Chaque point est la médiane des mesures de montée dans une tranche de 250 m. Le tableau donne aussi la médiane des écarts calculés niveau par niveau. [Données du tracé](../assets/saumos/merignac-20260724.csv) · [Calcul et tracé Python](https://github.com/filippi/analyst-lectures/blob/main/animations/profil_saumos.py)

**2. Observé au-dessus du feu.** Sur la vue Aqua/MODIS du 24, le bassin d’Arcachon est en bas de l’image, l’estuaire de la Gironde à droite. En remontant depuis le bassin, on distingue une colonne au relief marqué qui s’étale vers le nord-ouest. L’image quotidienne documente la forme du panache. Sur le suivi public du même après-midi, un observateur signale explicitement un sommet de pyroCu sur l’imagerie visible à **15 h 00 UTC, soit 17 h 00 locales**. C’est l’heure du signalement. L’animation géostationnaire permet de reprendre la séquence antérieure. [Observation horodatée](https://forums.infoclimat.fr/f/topic/61034-incendies-2026/?page=35#comment-4117693) · [Séquence Meteosat-12 du 24 juillet, EUMETSAT](https://www.youtube.com/watch?v=AW3CACTOmnw)

![Gironde vue du satellite Aqua le 24 juillet 2026. La fumée s’étend vers le nord-ouest et un sommet bourgeonnant se détache au nord du bassin d’Arcachon. Nord en haut.](../assets/saumos/aqua-20260724.jpg)

Image en couleurs naturelles, réflectance corrigée MODIS/Aqua, NASA EOSDIS GIBS. Emprise de 1,85° O à 0,38° O et de 44,38° N à 45,42° N. Nord en haut. La date désigne la mosaïque quotidienne. [Requête de téléchargement du cadrage original](https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap&LAYERS=MODIS_Aqua_CorrectedReflectance_TrueColor&STYLES=&SRS=EPSG:4326&BBOX=-1.85,44.38,-0.38,45.42&WIDTH=750&HEIGHT=750&FORMAT=image/jpeg&TIME=2026-07-24)

**3. Diagnostic de la séquence.** Le sondage permettait d’envisager une montée sèche suivie d’une condensation si la colonne gardait assez de flottabilité. L’imagerie et le signalement étayent un **pyroCu présent dans l’après-midi**. La minute des premières gouttelettes, l’altitude réelle de la base et la part du nuage dans la progression de la lisière restent indéterminées avec ces pièces. Pour le rejeu, consigner séparément l’heure du lâcher, l’heure d’acquisition de chaque image et l’heure à laquelle quelqu’un a formulé le diagnostic.

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#condensation) · [Saumos (24 juillet)](sondage-saumos-24.md) · [Saumos (25 juillet)](sondage-saumos-25.md) · [Saumos (26 juillet)](sondage-saumos-26.md) · [Bald Fire](sondage-bald.md) · [Rocky Fire](sondage-rocky.md) · [Saumos (nuit précédant le 25 juillet)](sondage-saumos-25-nuit.md).
