# Embrasement accéléré en ravin

Un feu entre au pied d’un ravin alors que sa progression était encore lente. **Comment établir que la tête accélère pendant la montée ?** La surface finale ou une photographie de grandes flammes ne donne pas cette chronologie.

## Description · Quand la montée du feu renforce l’appel d’air

Dans un ravin, les parois rapprochent le combustible des flammes et concentrent les échanges de chaleur. La pente favorise le préchauffage en amont. L’ascendance alimentée par la combustion peut renforcer un courant entrant le long du ravin, incliner les flammes et accroître le préchauffage de la portion suivante. Cette rétroaction peut conduire à une accélération sur une même pente sous un vent ambiant peu changeant. La position de l’allumage, l’ouverture du ravin et la continuité de la végétation conditionnent cette évolution. [Viegas et Pita, expériences en ravin](bibliographie.md#r12)

## Anticiper · Où un nouveau foyer pourrait-il engager le ravin ?

À **H − 12 h**, identifier le fond du ravin, sa pente longitudinale, ses parois, les ruptures de végétation et la sortie en crête. Examiner séparément le vent régional et un scénario de feu entrant par la base, y compris par saute. À **H − 2 h**, rechercher un départ réellement établi en contrebas et dater le contour le plus récent sur chaque paroi. Une accélération peut commencer à une échelle plus petite que la maille du modèle météo.

## Observer · La distance parcourue augmente-t-elle ?

| Instrument | Lecture |
|---|---|
| Caméras orientées ou imagerie thermique aérienne | Choisir des repères fixes sur le même versant. Reporter la position du même bord du feu à intervalles connus, en corrigeant la perspective avec le relief. |
| Anémomètres et station de crête | Comparer le vent en amont du feu et au passage du front. Une pointe enregistrée dans le panache peut résulter de la circulation créée par le feu. |
| Journal de terrain et contours horodatés | Vérifier les heures de passage dans le talweg puis vers la crête. Isoler les foyers allumés plus haut par des brandons avant de calculer une vitesse de front. |

## Conséquences · Recalculer le temps jusqu’à la crête

Si la même tête parcourt des distances croissantes sur des intervalles égaux, extrapoler sa première vitesse surestime le temps restant avant son passage en crête. Préciser si les distances sont mesurées sur la pente ou en projection horizontale. Lorsque le front disparaît derrière un épaulement, garder une fourchette entre la dernière et la première position visibles.

## Rejeu · Freixo de Espada à Cinta, Portugal, 5 août 2003

Sur un versant du Douro, les témoins décrivent une courte portion de lisière encore active en bas de pente, puis une montée qui atteint la crête en quelques minutes. Une station située en haut se trouve sur le passage du feu. Ses enregistrements à pas de dix minutes donnent un vent moyen atteignant **63,8 km/h** et un maximum de **96 km/h**. Ces valeurs mesurent l’air au capteur pendant l’épisode. Pour étudier l’accélération de la lisière elle-même, il faut les lire avec la carte du ravin et les témoignages. [Reconstitution FirEUrisk, section 8.2.1, figures 15 à 18](https://fireurisk.eu/wp-content/uploads/2025/02/D2.6-Handbook-with-guidelines-Final-approved_EN.pdf#page=64)

![Contour annuel de Freixo et six centres de pixels THERRA, distingués selon le jour du passage.](../assets/figures/freixo.png)

Le 5 août à **13 h 49 UTC**, un centre de pixel du cluster se trouve dans le contour annuel ICNF. Cinq autres y sont détectés les 6 et 7. Le contour et les détections rattachent le cas au secteur brûlé. Leur pas de temps ne permet pas de mesurer la montée de quelques minutes rapportée dans le ravin. [THERRA · A5I2XYA_L7Y](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=A5I2XYA_L7Y) · [Polygone ICNF 29832](https://sigservices.icnf.pt/server/rest/services/BDG/areas_ardidas/MapServer/12/29832) · [Données du contour](../assets/freixo/icnf-29832.geojson) · [Centres de pixels utilisés](../assets/freixo/detections.json) · [Archive THERRA v1](https://doi.org/10.5281/zenodo.24379819)

## Animation · Lire cinq positions à intervalles égaux

<video controls playsinline preload="none" poster="../assets/figures/ravin.png" src="../assets/figures/ravin.mp4" aria-label="Schéma en plan d’un ravin. Cinq positions d’une lisière sont relevées à intervalles égaux. Leur espacement augmente en remontant le talweg."></video>

Suivre le centre de la lisière sur l’axe du talweg. Comparer les distances entre deux positions successives. La progression dessinée illustre la méthode de lecture et les positions de Freixo restent celles documentées par le retour d’expérience. [Figure fixe](../assets/figures/ravin.png) · [Vidéo MP4](../assets/figures/ravin.mp4) · [Script de l’animation et de la carte](https://github.com/filippi/analyst-lectures/blob/main/animations/relief.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#axes) · [Freixo de Espada à Cinta](sondage-freixo.md).

[Précédent · Propagation latérale sous le vent d’une crête](lateral.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Appel d’air et convergence au front](appel-air.md)
