# Condensation et pyrocumulus

**À quel moment voit-on apparaître un nuage dans la colonne de fumée ?** Suivre le lieu où les premiers bourgeonnements se reforment permet de relier le cumulus au foyer.

## Description · La première condensation dans le panache

L’air chaud du panache incorpore de l’air ambiant en montant. Si le mélange se refroidit jusqu’à saturation, de l’eau se condense en gouttelettes. La chaleur latente libérée contribue à entretenir l’ascendance. Une couche sèche ou stable au-dessus peut interrompre ce développement. Le nuage nourri par le feu est un *cumulus flammagenitus*, souvent appelé **pyroCu**. L’humidité de l’air entraîné joue un rôle important dans le bilan en eau. [Lareau et Clements](bibliographie.md#r20) · [Luderer et al.](bibliographie.md#r45) · [Atlas international des nuages de l’OMM](https://cloudatlas.wmo.int/en/flammagenitus.html)

## Anticiper · Le mélange peut-il atteindre la saturation ?

À **H − 12 h**, repérer couches humides, inversions et cisaillement sur le profil. Comparer le niveau de condensation d’une parcelle de surface soulevée (LCL) et le niveau de condensation convective (CCL), estimé pour une parcelle chauffée près du sol. À **H − 2 h**, reprendre l’humidité observée en amont et la hauteur déjà atteinte par la fumée. Les propriétés du mélange dans la colonne évoluent avec l’entraînement. Dessiner une plage plausible de hauteurs de base. [Profils et niveaux de condensation](bibliographie.md#r20)

## Observer · Le bourgeonnement se reforme-t-il dans la colonne ?

| Instrument | Lecture et vérification |
|---|---|
| Caméra orientée ou séquence visible géostationnaire | Suivre les contours d’un bourgeonnement qui se renouvelle au sommet de la fumée. Vérifier si un cumulus préexistant traverse la ligne de visée et tenir compte du décalage apparent dû à l’altitude. |
| Lidar et radiosondage voisin | Chercher la transition de rétrodiffusion vers les gouttelettes, puis comparer l’altitude de cette transition aux niveaux de condensation du profil, avec la même référence verticale. |
| Infrarouge satellitaire et radar | Suivre le refroidissement et la croissance éventuelle du sommet. Un petit pyroCu peut être masqué dans un pixel ou rester sous le faisceau radar. |

## Conséquences · Que devient l’ascendance au-dessus de la base ?

Une colonne qui condense peut transporter fumée et particules plus haut. Suivre si le nuage s’érode entre deux bouffées ou si plusieurs tours successives gagnent de l’altitude. Le passage au stade profond demande des indices supplémentaires de croissance verticale et de glaciation. [Convection profonde](pyrocb.md) · [Exercice sur Saumos et sondage de Bordeaux-Mérignac](panache-pyrocu.md)

## Rejeu · Bald Fire et Rocky Fire, Californie, 2014 et 2015

Sur ces deux feux, Lareau et Clements combinent lidar mobile et radiosondages à proximité du panache. Ils identifient la transition entre fumée et gouttelettes, puis comparent la base mesurée aux niveaux calculés. Dans les deux cas, **le CCL approche mieux la base observée que le LCL de surface**, situé trop bas. Pour rejouer l’analyse, masquer d’abord la base observée et proposer sa hauteur sur le profil, puis la confronter à la coupe lidar. [Étude et figures des deux incendies](https://acp.copernicus.org/articles/16/4005/2016/) · [THERRA · Bald · AoEBTYBT2eA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoEBTYBT2eA) · [THERRA · Rocky · AoM4CIBVucc](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoM4CIBVucc)

## Animation · Repérer la première saturation

<video controls playsinline preload="none" poster="../assets/figures/panache_pyrocu.png" src="../assets/figures/panache_pyrocu.mp4" aria-label="Repérer la première saturation"></video>

Arrêter l’animation quand température et point de rosée se rejoignent. Le premier condensat apparaît à ce niveau dans ce modèle de parcelle idéalisé. La dilution réelle d’une colonne est documentée dans l’étude de Bald et Rocky. [Figure fixe](../assets/figures/panache_pyrocu.png) · [Vidéo MP4](../assets/figures/panache_pyrocu.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/panache_pyrocu.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#condensation) · [Bald Fire](sondage-bald.md) · [Rocky Fire](sondage-rocky.md).

[Précédent · Panache sec, ascendance et entraînement d’air ambiant](panache-sec.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Pyroconvection humide profonde et pyroCb](pyrocb.md)
