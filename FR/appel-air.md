# Appel d’air et convergence au front

La fumée basse se dirige vers la lisière alors que la station au vent indique toujours le même flux. **Quels secteurs alimentent la colonne, et jusqu’où le feu modifie-t-il le vent près du sol ?**

## Description · L’air qui monte doit être remplacé

La combustion chauffe l’air. Le mélange chaud s’élève par flottabilité et de l’air environnant afflue vers la base de la colonne. On parle d’**appel d’air** pour cette composante dirigée vers le feu. On parle de **convergence** lorsque les écoulements se rapprochent dans l’espace. Le vent d’un seul point peut tourner sans qu’il y ait convergence. Sous un vent ambiant soutenu, l’appel d’air peut se manifester par une accélération d’un côté et un ralentissement de l’autre, même si les deux vents gardent le même sens. [Mesures d’El Portal](bibliographie.md#r18) · [Expérience FireFlux II](bibliographie.md#r15)

## Anticiper · Quel vent soufflerait ici en l’absence du feu ?

À **H − 12 h**, repérer le vent de fond, les brises, les couloirs de relief et l’heure des bascules attendues. Choisir une station témoin exposée au même régime, à l’écart du panache. À **H − 2 h**, reporter la position du front et des flancs actifs. Une source de chaleur concentrée et une colonne peu inclinée rendent plausible une circulation locale vers la base. Un calcul couplé peut en proposer la forme. Le vent d’un modèle atmosphérique sans feu sert de référence pour quantifier l’écart. [Outils de prévision](prevision.md)

## Observer · Les vents se dirigent-ils vers la même lisière ?

| Instrument | Lecture et vérification |
|---|---|
| Anémomètres horodatés, de part et d’autre du front, et station témoin | Tracer les vecteurs dans le sens où va l’air. Comparer à même heure leur composante perpendiculaire au front, puis aux minutes précédentes. Une rotation simultanée au témoin invite à vérifier une bascule régionale. |
| Caméra fixe orientée, observations de terrain | Suivre la fumée basse de plusieurs foyers par rapport à des repères fixes. Une vue latérale de la colonne renseigne surtout sur son inclinaison en altitude. |
| Lidar Doppler ou radar Doppler proche | Positionner le faisceau et la base du panache. Sur une même radiale, rechercher des vitesses qui se rapprochent de la base des deux côtés. Vérifier la hauteur réellement échantillonnée et la convention de signe. |
| Satellite thermique et Tabula Caloris | Ouvrir le cluster, placer les observations de vent autour des foyers actifs au moment du passage. Les pixels renseignent sur la position de la source chaude. |

## Conséquences · Quel flanc change d’exposition ?

Sur le flanc où l’appel d’air renforce le vent de fond, les flammes peuvent s’incliner davantage. Sur le flanc opposé, le vent peut faiblir ou changer de sens. Si la colonne se déplace vers un autre foyer, reprendre cette lecture avec la nouvelle position. Un écoulement qui **s’éloigne** de la colonne sur plusieurs stations successives appelle une autre hypothèse, notamment le passage d’un courant de densité. [Expérience de terrain](bibliographie.md#r15)

## Rejeu · El Portal, Californie, 28 juillet 2014

Sur le flanc nord du feu, Lareau et Clements balaient la base de la colonne au lidar Doppler. Dans leur **figure 5**, repérer d’abord le lidar, puis les points A et B. Sur le côté éloigné, l’air se rapproche de l’instrument à **2 à 3 m/s**. Sur le côté proche, il s’en éloigne faiblement. Les deux mouvements sont dirigés vers la base. Les auteurs estiment la **composante radiale de la convergence à environ 0,05 s⁻¹** et retrouvent une perturbation du vent jusqu’à environ **1 km** d’un côté. Ce sont une mesure dans l’axe du balayage et une portée observée sur ce feu. Une seconde direction de mesure serait nécessaire pour reconstituer le vent horizontal complet. [Lareau et Clements, 2017, fig. 1 et 5](https://doi.org/10.1175/JAMC-D-16-0384.1) · [THERRA · Apq2Y4BT1J8](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=Apq2Y4BT1J8) · [Clé native et détections](feux-therra.md)

![Le lidar est à gauche. En A, l’air s’en éloigne vers le front. En B, il se rapproche du lidar, également vers le front.](../assets/figures/el-portal-convergence.png)

## Animation · Comparer le vent aux deux flancs

<video controls playsinline preload="none" poster="../assets/figures/appel-air.png" src="../assets/figures/appel-air.mp4" aria-label="Comparer le vent aux deux flancs"></video>

Avant la montée de la colonne, A, B et le témoin indiquent le même vent. Mettre la vidéo en pause quand le vent s’inverse en B. A et B alimentent désormais le front tandis que le témoin garde sa direction. Les flèches représentent le vent total dans une situation idéalisée. [Figure fixe](../assets/figures/appel-air.png) · [Vidéo MP4](../assets/figures/appel-air.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/convection_feu.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#ascension-seche) · [El Portal](sondage-el-portal.md) · [FireFlux I](sondage-fireflux1.md) · [FireFlux II](sondage-fireflux2.md).

[Précédent · Embrasement accéléré en ravin](ravin.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Pulsations et turbulence des flammes](pulsations.md)
