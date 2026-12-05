# Convection sèche de couche limite, thermiques et rouleaux

Deux lisières proches subissent des rafales différentes sous le même vent régional. **L’organisation du brassage diurne peut-elle expliquer cette différence avant même que le feu modifie l’écoulement ?**

## Description · Des ascendances à l’échelle de la couche mélangée

Le chauffage du sol crée des bouffées d’air plus chaud et plus flottant, les **thermiques**. Les ascendances s’accompagnent de descentes compensatrices. En présence de vent et de cisaillement, ces mouvements peuvent s’organiser en **rouleaux** dont les axes s’alignent approximativement avec le vent moyen de la couche. En coupe transversale, l’air monte entre deux rouleaux et redescend dans la bande suivante. Cette circulation peut exister en air clair et sur une région beaucoup plus large que le feu. [Engel et al.](bibliographie.md#r03)

## Anticiper · La couche diurne peut-elle s’organiser ?

À **H − 12 h**, comparer l’ensoleillement prévu, la hauteur du sommet de la couche mélangée et le profil de vent qui la traverse. Des champs de vitesse verticale à haute résolution peuvent suggérer une organisation en bandes. Leur orientation et leur espacement sont plus robustes à examiner que la position prévue d’une seule bande. À **H − 2 h**, reprendre ces hypothèses avec les profils disponibles, la couverture nuageuse réelle et les contrastes entre stations de plaine.

## Observer · Chercher une répétition dans l’espace

| Instrument | Lecture |
|---|---|
| Satellite visible | Si les ascendances atteignent la saturation, des rues de cumulus peuvent en matérialiser les axes. En air sec, les ascendances peuvent rester transparentes. |
| Radar Doppler en air clair ou lidar à balayage | Lorsque des diffuseurs sont présents, rechercher une alternance de bandes cohérentes jusque hors du panache. Tenir compte de l’orientation du faisceau pour interpréter la vitesse radiale. |
| Réseau de stations et caméras | Comparer des stations disposées en travers des bandes. Une seule série de rafales, ou une spirale isolée dans la fumée, laisse l’organisation régionale indéterminée. |

## Conséquences · Comparer des lisières voisines

Les branches descendantes peuvent rabattre de l’air plus rapide, tandis que les ascendances peuvent reprendre une partie de la fumée ou des particules déjà soulevées. Pour établir une modulation du feu, comparer des secteurs traversés successivement par les bandes avec des secteurs voisins hors de ces bandes. Dater le vent, les observations de fumée et les changements de progression séparément.

## Rejeu · Kilmore East, Black Saturday, 7 février 2009

Pour Victoria, Engel et al. reproduisent des rouleaux dans une simulation à maille de **444 m**. Une seconde étude centrée sur Kilmore East reproduit aussi une convection en rouleaux, plus courte et moins cohérente. L’accord porte sur la possibilité d’un brassage organisé. L’écart entre les simulations illustre l’incertitude sur la bande précise qui aurait rencontré une lisière. Le changement de propagation le mieux reconstitué ce jour-là reste la bascule ultérieure sur le flanc oriental. [Engel et al.](https://doi.org/10.1002/qj.1986) · [Simulation couplée de Kilmore East](https://doi.org/10.1029/2017MS001245) · [Rejeu de la bascule](front-froid.md)

Les deux passages thermiques documentent le secteur ouest du complexe. Le premier précède la bascule, le second a lieu la nuit suivante en heure locale. Pour étudier les rouleaux, comparer plutôt les bandes **en amont** du panache aux champs de mouvement vertical de la simulation. [THERRA · C-RIaIBJjRM](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C-RIaIBJjRM) · [THERRA · C-RIY4BJja4](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C-RIY4BJja4)

## Animation · Lire le mécanisme

<video controls playsinline preload="none" poster="../assets/figures/rouleaux.png" src="../assets/figures/rouleaux.mp4" aria-label="Schéma animé du phénomène. Regarder la coupe perpendiculairement au vent moyen."></video>

Regarder la coupe perpendiculairement au vent moyen. Suivre une flèche pendant une rotation complète, puis comparer le mouvement de l’air entre deux rouleaux adjacents. Une même circulation donne des bandes d’ascendance et de descendance. [Figure fixe](../assets/figures/rouleaux.png) · [Vidéo MP4](../assets/figures/rouleaux.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/couche_limite.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#ascension-seche) · [Kilmore East](sondage-kilmore.md).

[Précédent · Jet de basses couches](jet.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Inversions et dessèchement nocturne](inversion.md)
