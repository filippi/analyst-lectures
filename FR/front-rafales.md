# Courant de densité, front de rafales et système orageux extérieur

**Un orage passe à côté du feu. La limite de vent qui s’en détache peut-elle atteindre le feu avant la pluie ?**

## Description · L’air froid avance au-delà de l’averse

Les descendances d’une ou plusieurs cellules regroupent de l’air refroidi près du sol. Cette masse plus dense s’étale sous l’air ambiant. Son bord d’attaque est le **front de rafales**. Dans un système convectif organisé, un courant de moyenne altitude entrant par l’arrière (*rear-inflow jet*) peut renforcer le vent dans les basses couches. Le bord de l’air froid, le noyau de pluie et ce courant en altitude ont des positions et des vitesses distinctes. [Reconstruction de Pedrógão Grande](bibliographie.md#r26)

## Anticiper · D’où peut arriver la limite ?

À **H − 12 h**, repérer les systèmes convectifs possibles dans une région assez large pour inclure les orages voisins. Examiner leur trajectoire, le relief entre l’orage et le feu et l’orientation des lisières. À **H − 2 h**, reporter deux positions datées du bord de rafales. Estimer une fenêtre d’arrivée avec sa vitesse perpendiculaire au bord. La trajectoire du maximum de pluie donnerait un autre résultat. Actualiser cette fenêtre à chaque nouveau balayage.

## Observer · Retrouver la même limite sur plusieurs instruments

| Instrument | Produit et lecture |
|---|---|
| Radar Doppler | Suivre la fine ligne de réflectivité ou la discontinuité de vitesse à basse élévation. Les coupes verticales permettent de rechercher séparément un courant descendant depuis l’arrière du système. |
| Stations, baromètres et réseaux de vent | Ordonner les bascules, rafales, hausses de pression et baisses de température par heure de passage. Comparer les variations de pression à station fixe. Noter hauteur et exposition des capteurs. |
| Caméras et positions des lisières | Vérifier quand le panache change d’orientation et quel flanc se met à progresser. Une veine de vent en altitude peut incliner le panache avant la réponse du feu au sol. |

## Conséquences · Une même bascule peut atteindre deux fronts

Dessiner les secteurs exposés au nouveau vent sur chaque feu encore indépendant. Si deux fronts sont proches, une bascule peut les rapprocher. Une fois les fronts réunis, le feu peut produire une circulation propre qui complique l’attribution des rafales suivantes. [Courants orageux](bibliographie.md#r26) · [Jonction des fronts](bibliographie.md#r34)

## Rejeu · Escalos Fundeiros et Regadas, Pedrógão Grande, 17 juin 2017

Pinto et ses collègues suivent un système convectif **extérieur** aux deux feux. Après **16 h 30 UTC**, ses écoulements affectent le secteur. Entre **17 h et 17 h 15 UTC**, une caméra montre le panache d’Escalos Fundeiros rabattu vers le sol. Les données Doppler et les vents des parcs éoliens documentent ensuite le renforcement et la rotation du vent. La jonction des deux fronts est située **vers 18 h 30–18 h 40 UTC** par la reconstruction de terrain. Le cluster thermique est commun aux deux foyers. Leurs positions et leur heure de jonction sont établies par l’enquête au sol. [Pinto et al., fig. 2, 12 et 16](https://doi.org/10.3390/atmos13030414) · [THERRA · Escalos Fundeiros et Regadas · A5BFmoBZRTI](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=A5BFmoBZRTI)

## Animation · Dater le passage du même bord

<video controls playsinline preload="none" poster="../assets/figures/front-rafales.png" src="../assets/figures/front-rafales.mp4" aria-label="Dater le passage du même bord"></video>

Suivre le bord bleu. Il passe d’abord sur A, puis sur B, puis sur la lisière. L’intervalle entre les deux stations informe sur son déplacement. Le noyau de pluie reste éloigné du feu dans cet exemple. [Figure fixe](../assets/figures/front-rafales.png) · [Vidéo MP4](../assets/figures/front-rafales.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/orages.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#descente) · [Escalos Fundeiros et Regadas](sondage-pedrogao.md).

[Précédent · Rafale descendante humide](microburst-humide.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Descendances et écoulement sortant d’une cellule issue du feu](sortie-pyroconvective.md)
