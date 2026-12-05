# Propagation latérale sous le vent d’une crête

Sur une vidéo, le feu gagne du terrain le long d’une crête tandis que le vent général la franchit presque de face. **La lisière progresse-t-elle latéralement sur le versant abrité, ou voit-on des feux distincts qui se rejoignent ?**

## Description · Pourquoi une propagation en travers du vent ?

Un écoulement traversant une crête peut se séparer du sol et créer une circulation tourbillonnaire sur le versant sous le vent. Si un feu actif atteint cette zone, le mouvement de l’air, renforcé par l’ascendance du feu, peut favoriser une propagation rapide le long de la crête et des sautes à courte distance. Ce mécanisme est appelé *vorticity-driven lateral spread* (VLS). Une extension latérale peut aussi résulter d’une bascule du vent régional ou de foyers secondaires qui fusionnent. Pour départager ces scénarios, il faut retrouver le versant sur lequel le feu s’est développé. [Étude de modélisation](bibliographie.md#r14) · [Observations sur l’Airport Fire](bibliographie.md#r13)

## Anticiper · Où la lisière rencontrera-t-elle le versant abrité ?

À **H − 12 h**, repérer les crêtes que le vent prévu franchit transversalement, puis le versant sous le vent et les tronçons où la lisière pourrait le rejoindre. En coupe, examiner la pente, les ruptures de relief et la possibilité d’un décollement. À **H − 2 h**, actualiser le sens du vent avec des mesures exposées en crête et reporter les foyers déjà établis en aval. Une rotation du vent peut changer le versant concerné avant que le feu l’atteigne.

## Observer · Suivre deux directions sur le même fond de carte

| Instrument | Lecture |
|---|---|
| Caméra fixe horodatée et relief géoréférencé | Repérer des points fixes sur la crête et sur les deux versants. À chaque image, relever la lisière visible et les nouveaux foyers isolés. Noter les secteurs masqués par le relief ou la fumée. |
| Stations au vent et sous le vent, lidar Doppler s’il est disponible | Chercher un flux incident persistant et une circulation locale différente en aval. Une caméra seule mesure un déplacement apparent et donne peu d’information directe sur le champ de vent. |
| Images thermiques et contours successifs | Comparer le déplacement parallèle à la crête avec le déplacement sous le vent. Vérifier si le feu a aussi franchi la crête depuis un versant caché. |

## Conséquences · Mesurer ce qui s’élargit

Sur un intervalle donné, mesurer séparément l’avancée latérale visible, l’extension de l’enveloppe jusqu’aux foyers secondaires et l’heure de leur jonction. Les secteurs exposés peuvent se prolonger sur le côté de la tête initiale. Un front continu et une série de sautes qui occupent soudainement un secteur produisent des vitesses apparentes différentes.

## Rejeu · Airport Fire, Californie, 10 septembre 2024

Depuis Santiago Peak, la caméra HPWREN orientée vers l’ouest fournit une image par minute. Sur **80 minutes**, McRae estime l’avancée latérale moyenne du bord de la zone active à **1,9 km/h**. Vers **11 h 29–11 h 31 PDT** (18 h 29–18 h 31 UTC), l’apparition de foyers secondaires étend aussi l’enveloppe d’environ **1,5 km sous le vent en deux minutes**. Cela correspond à 45 km/h pour l’enveloppe. Appliquer ce chiffre à la course latérale des flammes donnerait une lecture erronée du cas. Les images et l’emprise finale étayent le diagnostic de VLS. Elles laissent le champ de vorticité local à reconstituer. [McRae, sections 3.1–3.2 et vidéo source](https://doi.org/10.3390/fire9020079) · [THERRA · ApoIXIBm31Y](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=ApoIXIBm31Y)

## Animation · Suivre la crête et les foyers secondaires

<video controls playsinline preload="none" poster="../assets/figures/lateral.png" src="../assets/figures/lateral.mp4" aria-label="Vue en plan. Le vent traverse la crête. En aval, le bord du feu s’étend le long du versant et des foyers distincts apparaissent sur son côté."></video>

Repérer le premier instant où l’on mesurerait une avancée différente selon que l’on suit la lisière continue ou le foyer isolé le plus éloigné. La vidéo de terrain est disponible dans les compléments de l’article. [Figure fixe](../assets/figures/lateral.png) · [Vidéo MP4](../assets/figures/lateral.mp4) · [Animation Python](https://github.com/filippi/analyst-lectures/blob/main/animations/relief.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#axes) · [Airport Fire](sondage-airport.md).

[Précédent · Ressaut hydraulique, décollement et rotor sous le vent](ressaut.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Embrasement accéléré en ravin](ravin.md)
