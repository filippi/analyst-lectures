# Pulsations et turbulence des flammes

Sur une vidéo de lisière, une langue de flamme touche plusieurs fois une touffe d’herbe avant qu’elle brûle à son tour. **Comment distinguer ces contacts brefs du déplacement durable du front ?**

## Description · Un même point reçoit des bouffées successives

Dans une ligne de flammes, la flottabilité et le vent organisent des mouvements turbulents. Des langues chaudes avancent, se retirent et reviennent. À l’échelle d’une brindille, le rayonnement peut agir avant l’arrivée du front. Le contact avec les gaz chauds ajoute un apport convectif bref, puis de l’air plus frais peut à nouveau passer. Finney et ses collègues ont relié ces contacts intermittents à l’échauffement et à l’allumage de particules fines dans leurs expériences. [Finney et al., vidéos et mesures](bibliographie.md#r17) · [Singh et al., essais sous vent transversal](bibliographie.md#r39)

## Anticiper · À quelle échelle chercher le signal ?

À **H − 12 h**, le profil de vent renseigne sur la ventilation probable de la lisière. À **H − 2 h**, préciser son orientation et repérer les séquences où une caméra voit de profil la tête ou le flanc. Une prévision météo horaire ne peut dater le contact d’une langue de flamme avec un élément de végétation. L’analyse peut préciser où l’inclinaison des flammes rend ce contact plausible.

## Observer · Le repère reste fixe pendant que la flamme avance et recule

| Instrument | Lecture et vérification |
|---|---|
| Caméra fixe visible ou infrarouge | Choisir un repère devant le front. Compter les contacts et les intervalles pendant lesquels la flamme se retire. Dater séparément l’apparition d’une combustion qui persiste au repère. Vérifier la cadence, la perspective et la saturation du capteur. |
| Thermocouple ou capteur de flux rapide sur un site instrumenté | Synchroniser les pics avec la vidéo. Un thermocouple renseigne sur sa propre température. Des capteurs de flux adaptés permettent de séparer les échanges radiatifs et convectifs. |
| Satellite thermique, Tabula Caloris | Rattacher la séquence à un secteur du feu. La résolution du pixel et l’intervalle entre deux passages sont trop grands pour compter les bouffées de la flamme. |

## Conséquences · Mesurer la progression sur des allumages persistants

Le chauffage intermittent contribue à l’allumage en avant de la ligne. Pour estimer une vitesse de propagation, prendre deux repères où la combustion se maintient et mesurer leur distance et le temps entre leurs allumages. La pointe lumineuse la plus avancée donnerait une vitesse instantanée de flamme qui peut même changer de signe entre deux images. [Finney et al.](bibliographie.md#r17)

## Rejeu · Rat Creek, Montana, 16 août 2007

Frankman et ses collègues ont disposé des capteurs à **1 m au-dessus du sol** sous un feu de cimes. La figure 4c permet de suivre le passage du front au même point. Le flux radiatif reçu culmine à près de **300 kW/m²**. Le flux convectif atteint **42 kW/m²** et présente aussi des épisodes de refroidissement. Le capteur en sous-bois documente l’alternance des échanges locaux. Il n’y avait pas de caméra à ce point pour attribuer une fréquence de pulsation aux flammes dans les cimes. Les vidéos expérimentales de Finney complètent cette mesure avec une vue directe des contacts. [Frankman et al., tableau 1 et fig. 4c](https://doi.org/10.1071/WF11097) · [Finney et al., vidéos](https://doi.org/10.1073/pnas.1504498112)

Le 16 août, THERRA retrouve cinq centres de pixels dans un rayon de 3 km autour de la position publiée du capteur. Le plus proche est à environ 1,27 km. Ce rapprochement identifie le secteur du feu à l’échelle satellitaire. [THERRA · AokSLIBGvhg](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AokSLIBGvhg) · [Clé native et heure du passage](feux-therra.md)

## Animation · Dater les contacts au même repère

<video controls playsinline preload="none" poster="../assets/figures/pulsations.png" src="../assets/figures/pulsations.mp4" aria-label="Dater les contacts au même repère"></video>

À chaque franchissement du trait pointillé, la pointe de la flamme atteint la distance du repère. Compter les contacts, puis comparer leur durée. La courbe représente la portée géométrique de la flamme dessinée. [Figure fixe](../assets/figures/pulsations.png) · [Vidéo MP4](../assets/figures/pulsations.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/convection_feu.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#panache) · [Rat Creek](sondage-rat-creek.md).

[Précédent · Appel d’air et convergence au front](appel-air.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Panache sec, ascendance et entraînement d’air ambiant](panache-sec.md)
