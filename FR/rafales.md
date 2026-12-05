# Rafales fortes et mélange vertical

Une station annonce une rafale au passage du front de flammes. Une seconde station située en amont enregistre aussi des pointes de vent, avant l’arrivée de la fumée. **Quelle part du signal l’atmosphère ambiante peut-elle expliquer ?**

## Description · Comment du vent rapide atteint-il le sol ?

Le vent peut souffler plus fort à quelques centaines de mètres qu’à hauteur de la végétation. Quand le sol chauffe, les mouvements turbulents brassent une couche de plus en plus profonde. Des mouvements descendants y transportent momentanément de l’air ayant une vitesse horizontale plus élevée. Si l’air incorporé est aussi plus pauvre en vapeur d’eau, l’arrivée des rafales peut coïncider avec une baisse du point de rosée. Le cisaillement peut lui aussi produire de la turbulence. [Charney et Keyser](bibliographie.md#r06) · [Sources de turbulence près d’un feu](bibliographie.md#r42)

## Anticiper · Le mélange atteindra-t-il la couche rapide ?

À **H − 12 h**, repérer sur les profils prévus l’altitude du vent rapide, l’épaisseur de la couche stable qui le sépare du sol et le contraste d’humidité. Comparer ces altitudes **au-dessus du sol** à la profondeur de mélange prévue au fil de la journée. À **H − 2 h**, reprendre le sondage le plus récent et les stations exposées hors du panache. Un réchauffement plus lent sous les nuages peut retarder le brassage. La vitesse en altitude renseigne sur l’air disponible, avec une grande incertitude sur la rafale qui atteindra un point précis.

## Observer · Quel signal précède le feu ?

| Instrument | Lecture |
|---|---|
| Anémomètres exposés et terrain | Comparer le vent moyen et les maxima avec les mêmes durées de mesure. Noter si les bouffées touchent plusieurs sites en amont avant d’atteindre la lisière. |
| Thermomètre, hygromètre, radiosondage ou profileur | Suivre le point de rosée et la profondeur brassée. Une baisse d’humidité relative accompagnant le seul réchauffement donne peu d’information sur l’origine de l’air. |
| Images radar, observations du panache | Rechercher une averse ou un écoulement sortant d’une colonne si les rafales arrivent depuis un secteur particulier. Un front de rafales orageux appelle une autre explication. |

## Conséquences · Relier une bouffée à un secteur

Noter l’heure de la rafale, puis celle d’un changement de direction des flammes, d’une avancée de la lisière ou d’une saute. La turbulence produite par le feu lui-même peut renforcer la variabilité au contact de la ligne. Une station située à distance décrit l’environnement du feu et permet de tester l’extension spatiale du signal.

## Rejeu · Double Trouble, New Jersey, 2 juin 2002

À **13 h 25 locales** (17 h 25 UTC), les équipes signalent environ **64 km/h** sur le feu. À 14 h 01, elles signalent le franchissement de la Garden State Parkway. Les stations documentent une baisse d’humidité et un renforcement du vent. La simulation de Charney et Keyser relie cette évolution à l’approfondissement de la couche mélangée. Le relevé de terrain établit la force du vent signalé au feu. Attribuer chacune des bouffées au mélange demanderait des mesures simultanées en altitude et à la lisière. [Journal du New Jersey Forest Fire Service, tableau 1](https://research.fs.usda.gov/download/treesearch/11872.pdf) · [Étude de la couche mélangée](https://doi.org/10.1071/WF08191)

Le cluster correspond à deux détections dans le contour *Jakes Branch* à **03 h 09 UTC le 3 juin**, après la séquence de l’après-midi. [THERRA · AqExTIA8-t4](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AqExTIA8-t4)

## Animation · Lire le mécanisme

<video controls playsinline preload="none" poster="../assets/figures/rafales.png" src="../assets/figures/rafales.mp4" aria-label="Schéma animé du phénomène. Suivre la couche mélangée qui s’épaissit."></video>

Suivre la couche mélangée qui s’épaissit. Quand elle atteint l’air rapide, une descente turbulente peut donner une pointe de vent au sol. La flèche de surface raccourcit ensuite, même si le brassage persiste. [Figure fixe](../assets/figures/rafales.png) · [Vidéo MP4](../assets/figures/rafales.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/couche_limite.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#couches) · [Double Trouble](sondage-double-trouble.md).

[Précédent · Front froid et bascule](front-froid.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Jet de basses couches](jet.md)
