# Pyroconvection humide profonde et pyroCb

**Le nuage formé sur le feu continue-t-il de croître assez haut pour devenir un cumulonimbus ?** L’identification associe la continuité avec le foyer, la croissance du nuage et les signatures de glace en altitude.

## Description · Du cumulus au nuage profond

Une ascendance alimentée à sa base peut traverser une couche épaisse après condensation. Plus haut, gouttelettes surfondues et particules de glace peuvent coexister. Un sommet fibreux ou une enclume atteste une évolution du nuage vers le stade de cumulonimbus. Le cisaillement peut déporter le sommet loin du foyer, tandis que le panache sous la base reste sous-saturé. Les décharges électriques constituent une confirmation supplémentaire lorsqu’elles sont attribuables à la colonne. [Observations du Pioneer Fire](bibliographie.md#r23) · [Inventaire mondial](bibliographie.md#r24)

## Anticiper · Quelle puissance la colonne devrait-elle fournir ?

À **H − 12 h**, examiner la profondeur de la couche sèche, l’humidité en moyenne troposphère, le cisaillement, la CAPE et la CIN, en précisant la parcelle choisie. La CIN représente l’énergie par unité de masse à fournir pour franchir les couches de flottabilité négative. À **H − 2 h**, comparer les profils proches du feu et suivre le **PFT** (*pyrocumulonimbus firepower threshold*). Un PFT plus bas, en gigawatts, signifie qu’une puissance thermique moindre suffit dans le modèle de Tory et Kepert pour atteindre la convection humide libre et profonde. La FRP satellitaire mesure la part rayonnée de la puissance du feu. La comparer directement au PFT conduirait à confondre deux grandeurs physiques. [Tory et Kepert, méthode et hypothèses](bibliographie.md#r21)

## Observer · Raccorder le foyer, la base et le sommet

| Instrument | Lecture et vérification |
|---|---|
| Imagerie géostationnaire visible et infrarouge | Suivre la naissance des tours sur la colonne, le refroidissement du sommet et les signatures de phase glace. Replacer le sommet dans le vent d’altitude et corriger la parallaxe. |
| Radar volumique, si possible polarimétrique | Suivre la montée du sommet d’écho à seuil de réflectivité constant. Examiner les hydrométéores et la géométrie des faisceaux. Le sommet d’écho peut se situer sous le sommet nuageux. |
| Réseau de foudre et stations | Recouper l’heure et la position des éclairs avec la cellule suivie. Chercher ensuite sous le vent une rafale, une bascule et un refroidissement pour dater un éventuel écoulement sortant. |

## Conséquences · Suivre séparément la colonne et ses effets au sol

Des précipitations peuvent se former puis s’évaporer dans l’air sec sous le nuage. L’air refroidi peut descendre et s’étaler au sol, déplaçant les secteurs exposés aux rafales. La foudre peut initier de nouveaux foyers. Dater chaque effet par les observations au sol ou le réseau de foudre, même lorsque la structure profonde est déjà établie au radar. [Inventaire des pyroCb](bibliographie.md#r24)

[Exercice radar à Saumos](lire-radar.md#momuy) · Dater le passage d’un écho ténu à un écho profond sur deux tours de Momuy.

## Rejeu · Pioneer Fire, Idaho, 29 août 2016

Les vues aériennes montrent la transition de la fumée vers le nuage. Le radar documente des sommets atteignant environ **12,1 km**. Le résultat le plus instructif du radar Doppler aéroporté est la position de l’ascendance extrême, **au moins 58 m/s sous la base nuageuse**, estimée vers 6 km d’altitude. L’essentiel de cette accélération mesurée s’est donc produit dans la partie encore sèche. Le nuage profond est établi par les autres vues de la colonne. [Rodriguez et al., figures 1, 2 et 4](https://doi.org/10.1029/2020GL089001) · [THERRA · AogNKYBXjbw](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AogNKYBXjbw)

## Animation · Suivre la croissance au-dessus de la base

<video controls playsinline preload="none" poster="../assets/figures/pyrocb.png" src="../assets/figures/pyrocb.mp4" aria-label="Suivre la croissance au-dessus de la base"></video>

Arrêter la séquence à la formation du premier nuage, puis lorsque la colonne pénètre dans la couche de phase mixte. Dans ce scénario, le sommet s’étale en altitude. La séquence représente une évolution possible depuis le pyroCu. [Figure fixe](../assets/figures/pyrocb.png) · [Vidéo MP4](../assets/figures/pyrocb.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/convection_feu.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#energies) · [Pioneer Fire](sondage-pioneer.md).

[Précédent · Condensation et pyrocumulus](pyrocumulus.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Regroupement de colonnes et combustion simultanée sur une grande profondeur](fusion-colonnes.md)
