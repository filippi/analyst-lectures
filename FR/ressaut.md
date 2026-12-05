# Ressaut hydraulique, décollement et rotor sous le vent

À Lahaina, un feu se propage de la montagne vers la côte sous un vent d’est. Plus tard, des secteurs latéraux s’activent. **Que devient le vent sur la lisière si la limite du courant descendant repasse de la mer vers les terres ?**

## Description · Repérer la fin du courant rapide

Sous une crête, une couche d’air stable peut dévaler la pente en devenant mince et rapide. Lors d’un **ressaut hydraulique atmosphérique**, cette couche ralentit et s’épaissit brusquement. L’air s’élève, et une partie de l’énergie du courant alimente la turbulence. Un **décollement** désigne l’endroit où l’écoulement quitte le versant. Un **rotor** est une circulation de retour organisée, souvent d’axe approximativement parallèle à la crête. Ces trois structures peuvent être voisines. Un ralentissement ou une rafale à une seule station ne suffit pas à conclure à un rotor. [Coupes lidar de Kühnlein et al.](bibliographie.md#r49)

## Anticiper · De quel côté du ressaut se trouve le feu ?

À **H − 12 h**, suivre le vent traversant la crête et la stabilité amont sur une coupe dans le sens du courant. En aval, chercher dans les sorties successives la fin du jet près du sol et le redressement des surfaces de température potentielle. Reporter la plage de positions possibles de la transition sur les lisières. À **H − 2 h**, examiner si le courant s’étend vers l’aval ou reflue sur la pente. Un faible décalage de position peut placer le même flanc dans un vent fort dirigé vers l’aval ou dans une zone de vent très variable.

## Observer · Quels indices renseignent sur la position du ressaut ?

| Instrument | Lecture |
|---|---|
| Stations en travers de la transition | Comparer rafales, direction et pression de part et d’autre. Rechercher une limite mobile entre le flux descendant et une zone plus calme ou de vent opposé. Noter les coupures de station. |
| Lidar Doppler ou profileurs | Suivre en coupe l’épaisseur du courant rapide et son soulèvement. Pour rechercher un rotor, vérifier la persistance d’un retour près du sol sous un courant de sens opposé en altitude. |
| Caméra latérale, images de mer, radar et contours de lisière | Localiser le soulèvement de fumée par rapport à la côte ou à la pente. La rugosité de la mer renseigne sur le vent au large. Pour le radar, calculer la hauteur du faisceau avant toute interprétation du vent de surface. |

## Conséquences · Rejouer l’avancée puis l’élargissement du feu

Tracer d’abord l’axe de la propagation sous le courant descendant. Quand la transition se déplace, reprendre les secteurs latéraux et arrière. Dater les foyers secondaires et les changements de direction du front, en tenant compte des brandons, des bâtiments et des discontinuités de combustible. Le ressaut est une hypothèse sur le **vent disponible** dans ces secteurs. Les contours successifs établissent leur réponse.

## Rejeu · Lahaina, ouest de Maui, 8 août 2023

<video controls playsinline preload="none" poster="../assets/figures/lahaina.png" src="../assets/figures/lahaina.mp4" aria-label="Cinq fenêtres de la simulation WRF-LES du 8 août. Le ressaut descend du versant vers la mer puis retourne à terre en soirée."></video>

**Mettre en pause à 15 h 30–16 h 15, puis à 22 h–22 h 45 HST.** L’ouest est à gauche sur la coupe. Le trait noir situe le secteur du départ et le rouge la position diagnostiquée du ressaut. Les teintes bleues correspondent à une composante du vent dirigée vers l’ouest. Chaque vue est une **moyenne simulée sur 45 minutes**. Les heures sont celles d’Hawaï (UTC − 10 h). Animation réalisée par découpage de la figure 1 de Timothy W. Juliano et al. (2024). [Vidéo de Lahaina](../assets/figures/lahaina.mp4) · [Figure originale](../assets/lahaina/juliano-fig1.png) · [Article et source de téléchargement](https://nhess.copernicus.org/articles/24/47/2024/) · [Licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/lahaina.py)

| Moment | Ce que les instruments ou le calcul permettent de dire |
|---|---|
| Après-midi | Dans WRF-LES, le ressaut atteint le large et le courant d’est traverse la ville. Entre **16 et 18 h HST**, le radar suit les échos du panache entraînés vers l’ouest. Le faisceau passe vers **1 100–1 200 m d’altitude** au-dessus de Lahaina. Il renseigne sur le transport à ce niveau. |
| Vers le coucher du soleil | Depuis Wailea, une photographie montre la fumée qui se redresse près de la côte et au large. Mass et Ovens y reconnaissent la signature d’un ressaut. La photographie contraint sa position à cet instant. Les pannes de stations limitent la reconstitution du vent dans la ville. |
| Soirée | Dans la simulation de Juliano et al., le ressaut commence à revenir vers la côte vers **18 h 45 HST**. Le modèle de propagation alimenté par ces vents reproduit une extension vers le nord, le sud et l’est. Dans une autre étude, le ressaut revient plus tôt sur terre quand on désactive la rétroaction du feu sur l’atmosphère. L’horaire du retour et la vitesse d’élargissement dépendent donc du calcul. |

[Mass et Ovens, observations radar et photographie, figure 17](https://doi.org/10.1175/WAF-D-23-0210.1) · [Juliano et al., figures 1 et 2](https://doi.org/10.5194/nhess-24-47-2024) · [Comparaison des calculs WRF-SFIRE avec et sans couplage](https://doi.org/10.3390/atmos15121424)

**Clé du feu de Lahaina · BdFoZIBk0vE.** Dans le périmètre MTBS nommé *Lahaina*, le premier centre de pixel retrouvé est horodaté du **9 août à 01 h 50 UTC**, soit le **8 août à 15 h 50 HST**. Cette détection situe un feu actif pendant la fenêtre de l’après-midi. La chronologie du ressaut vient des observations météorologiques et des simulations. [Ouvrir Lahaina dans THERRA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=BdFoZIBk0vE) · [Clé native et périmètre vérifié](feux-therra.md)

### Comparaison · Waroona et Yarloop, Australie-Occidentale, janvier 2016

Les équipes rapportent une pluie de brandons à Waroona vers **21 h le 6 janvier**, puis à Yarloop entre **19 h et 20 h 30 le 7** (heures locales, UTC + 8 h). Peace et al. proposent une interaction entre le jet bas, un ressaut près du Darling Scarp et le panache. Les témoignages établissent les retombées de brandons. Le calcul étaye un mécanisme de transport possible. [Reconstitution](bibliographie.md#r27) · [Simulation ACCESS-Fire](bibliographie.md#r55) · [THERRA · DJk4AoBWi_E](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=DJk4AoBWi_E)

## Animation · Déplacer le ressaut devant une lisière fixe

<video controls playsinline preload="none" poster="../assets/figures/ressaut.png" src="../assets/figures/ressaut.mp4" aria-label="Coupe de principe. Un ressaut se déplace de part et d’autre d’une lisière repérée au sol."></video>

Garder les yeux sur le triangle qui situe la lisière. Identifier les instants où elle se trouve sous la couche mince et rapide, puis sous la couche épaissie. [Image fixe](../assets/figures/ressaut.png) · [Vidéo MP4](../assets/figures/ressaut.mp4) · [Animation Python](https://github.com/filippi/analyst-lectures/blob/main/animations/relief.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#couches) · [Waroona (Yarloop)](sondage-waroona-7.md) · [Lahaina](sondage-lahaina.md).

[Précédent · Vent descendant, foehn et onde de montagne](foehn.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Propagation latérale sous le vent d’une crête](lateral.md)
