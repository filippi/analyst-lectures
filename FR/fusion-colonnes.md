# Regroupement de colonnes et combustion simultanée sur une grande profondeur

**Deux panaches se rejoignent dans le ciel. Quelle surface brûle simultanément en dessous ?** Une coupe verticale répond à la première question. La seconde demande des observations de l’activité au sol au même instant.

## Description · Deux géométries à distinguer

Deux ascendances issues de foyers voisins peuvent converger en altitude et alimenter un tronc commun. Au sol, des lisières actives en parallèle, une progression latérale ou des foyers secondaires peuvent former une zone étendue de combustion simultanée. La **profondeur de flamme** désigne ici l’épaisseur *horizontale* de cette zone dans le sens de propagation. À puissance totale donnée, la forme de la source modifie l’entraînement d’air ambiant et la capacité du panache à conserver sa flottabilité. [Simulations de géométrie du foyer](bibliographie.md#r46) · [Reconstruction de Grose Valley](bibliographie.md#r47)

## Anticiper · Quels foyers pourraient être actifs ensemble ?

À **H − 12 h**, cartographier les axes de propagation susceptibles de rapprocher deux foyers et le cisaillement susceptible de rapprocher ou de séparer leurs colonnes. À **H − 2 h**, préciser la durée d’activité des secteurs déjà franchis. Si la tête se déplace alors que l’arrière brûle encore avec flammes, la profondeur active peut augmenter. La différence entre deux périmètres successifs donne l’aire parcourue pendant un intervalle. Seule une observation de l’activité dans cet intervalle permet de juger de sa simultanéité.

## Observer · Raccorder deux pieds de colonne à un tronc commun

| Instrument | Lecture et vérification |
|---|---|
| Caméras depuis deux directions ou volumes radar successifs | Identifier deux pieds distincts et suivre leurs axes à plusieurs hauteurs. Vérifier qu’ils se rapprochent dans l’espace, car une seule photographie peut superposer des panaches distants. |
| Radar Doppler à proximité | Confronter les noyaux de réflectivité aux vitesses radiales à la même altitude. La convergence des noyaux et une éventuelle rotation réclament des signatures distinctes. |
| Imagerie thermique aéroportée, satellite et contours datés | Distinguer à la même heure les secteurs en flammes, les surfaces chaudes résiduelles et le périmètre cumulé. La clé THERRA permet de réunir les passages disponibles pour le secteur. |

## Conséquences · Réexaminer la hauteur et le secteur sous le vent

Si plusieurs foyers alimentent durablement la même ascendance, la colonne peut moins se diluer et s’élever davantage. Suivre alors le sommet, sa position sous le vent et les retombées. Une fusion vue en altitude suffit à réexaminer le transport des fumées. L’attribution d’une accélération au sol exige des positions horodatées des lisières concernées. [Badlan et al.](bibliographie.md#r46)

## Rejeu · Langdon Mountain et Grose Valley

**Langdon Mountain, Utah, 7 novembre 2019.** Au-dessus d’un brûlage dirigé, les coupes radar montrent le rapprochement de deux noyaux de forte réflectivité dans les **500 premiers mètres au-dessus du sol**. Dans la figure 7, comparer la réflectivité à la vitesse radiale dans les mêmes secteurs. Les deux champs étayent le regroupement des éléments de colonne. [Lareau et al., fig. 7](https://doi.org/10.1071/WF23045) · [THERRA · ApkxgYBdvzk](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=ApkxgYBdvzk)

**Grose Valley, Australie, 22 novembre 2006.** Les observations aériennes des secteurs en feu et l’évolution du sommet d’écho permettent à McRae et ses collègues de relier la progression latérale sous le vent du relief, le passage à une combustion étendue en surface et les poussées pyroconvectives. Ici, la pièce décisive pour expliquer l’alimentation du nuage est l’évolution de la zone en flammes au sol. [McRae et al., étude et cartes](https://nhess.copernicus.org/articles/15/417/2015/) · [THERRA · C-CGE4BFWbc](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=C-CGE4BFWbc)

## Animation · Lire la coupe entre deux foyers

<video controls playsinline preload="none" poster="../assets/figures/fusion-colonnes.png" src="../assets/figures/fusion-colonnes.mp4" aria-label="Lire la coupe entre deux foyers"></video>

Repérer la hauteur à laquelle les bords des colonnes se touchent. Elle s’abaisse lorsque les sources se rapprochent. Le dessin conserve deux bases distinctes pendant toute la séquence. [Figure fixe](../assets/figures/fusion-colonnes.png) · [Vidéo MP4](../assets/figures/fusion-colonnes.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/convection_feu.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#panache) · [Grose Valley](sondage-grose.md) · [Langdon Mountain](sondage-langdon.md).

[Précédent · Pyroconvection humide profonde et pyroCb](pyrocb.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Rafale descendante sèche](virga.md)
