# Panache sec, ascendance et entraînement d’air ambiant

**Une bouffée de fumée monte rapidement. Jusqu’où conserve-t-elle assez de flottabilité pour poursuivre son ascension ?** Suivre le même élément dans plusieurs images aide à distinguer son mouvement de celui du sommet apparent de la colonne.

## Description · Une bouffée qui monte incorpore de l’air

Le feu chauffe le mélange d’air, de gaz et de particules. À pression comparable, le mélange plus chaud est généralement moins dense que l’environnement et accélère vers le haut. En montant, il se détend et se refroidit. Les tourbillons du bord incorporent de l’air ambiant et diluent l’excès de température. Le vent déporte la colonne. Une couche stable peut freiner la montée et favoriser l’étalement de la fumée. **Sec** signifie ici que le mélange reste sous-saturé, même s’il contient de la vapeur d’eau. [Panache mesuré au lidar](bibliographie.md#r18) · [Bilan d’énergie](bibliographie.md#r19)

## Anticiper · Où la montée peut-elle ralentir ?

À **H − 12 h**, relever sur le radiosondage la profondeur de couche mélangée, les inversions et le vent aux différents niveaux. À **H − 2 h**, corriger la température de départ avec une station représentative et examiner l’étendue réellement active du feu. Comparer deux scénarios, une colonne qui s’étale sous l’inversion et des bouffées qui la dépassent brièvement. Le profil de l’atmosphère ambiante ne donne pas à lui seul la température ni le débit de la source.

## Observer · Suivre une structure identifiable

| Instrument | Lecture et vérification |
|---|---|
| Deux caméras orientées ou une caméra avec repères de distance | Relever la même bouffée sur deux images, sa hauteur et son déport. Une seule vue oblique confond déplacement en profondeur et ascension. |
| Lidar à balayage | Suivre dans les coupes de rétrodiffusion un bord de bouffée identifiable. Diviser sa variation de hauteur par l’intervalle entre les balayages. La vitesse Doppler mesurée directement est radiale. |
| Radiosondage et satellite visible | Comparer la couche d’étalement à l’altitude de l’inversion. Rechercher la première apparition de condensat pour réexaminer le diagnostic de panache sec. |

## Conséquences · Où retrouver la fumée et les brandons ?

L’ascendance peut soulever des particules et des brandons. Leur déport dépend ensuite des vents traversés et de leur vitesse de chute. L’altitude de la fumée aide à choisir le vent à examiner. Pour confirmer une saute, il faut aussi documenter un foyer distinct en aval. [Exercice sur le profil et les images de Saumos](panache-pyrocu.md)

## Rejeu · El Portal, Californie, 28 juillet 2014

Dans la **figure 6**, Lareau et Clements suivent le bord supérieur d’une même bouffée sur quatre balayages. Ses trois vitesses successives d’ascension sont estimées à **13,5, 10,7 puis 7,6 m/s**. La bouffée s’élargit en montant. La méthode suit un élément de fumée identifiable et suppose qu’on le retrouve dans le plan du balayage. La figure 5 du même article traite une autre question, celle de l’air qui converge vers sa base. [Lareau et Clements, 2017](https://doi.org/10.1175/JAMC-D-16-0384.1) · [THERRA · Apq2Y4BT1J8](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=Apq2Y4BT1J8)

## Animation · Suivre une bouffée dans le vent

<video controls playsinline preload="none" poster="../assets/figures/panache-sec.png" src="../assets/figures/panache-sec.mp4" aria-label="Suivre une bouffée dans le vent"></video>

Choisir une bouffée grise dès son apparition au sol. Elle s’élargit et se déporte pendant la montée. Les flèches bleues indiquent l’incorporation d’air sur le bord du panache. Les vitesses d’El Portal sont celles du rejeu ci-dessus. [Figure fixe](../assets/figures/panache-sec.png) · [Vidéo MP4](../assets/figures/panache-sec.mp4) · [Script Python](https://github.com/filippi/analyst-lectures/blob/main/animations/convection_feu.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#ascension-seche) · [El Portal](sondage-el-portal.md).

[Précédent · Pulsations et turbulence des flammes](pulsations.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Condensation et pyrocumulus](pyrocumulus.md)
