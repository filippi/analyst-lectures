# Lire la situation synoptique avant de prévoir le comportement du feu

Le 25 juillet 2026 à Saumos, une question se pose dès le matin. Si le vent tourne vers l’ouest et que l’atmosphère devient instable, faut-il d’abord surveiller un changement de tête du feu, une colonne qui condense ou une rafale venue d’une cellule voisine ? Les trois hypothèses appellent des observations différentes.

Ce film de **8 min 57 s**, en français et sans voix, propose **huit bulletins pédagogiques**, de 00 à 21 h de Paris, espacés de trois heures. Ils sont reconstruits avec des prévisions archivées. Les pictogrammes indiquent les branches à examiner. La vérification en station et au radar vient après le dernier bulletin.

<video id="film-synoptique" controls playsinline preload="metadata" tabindex="0" poster="../assets/synoptique/apercu.jpg" aria-label="Situations synoptiques et prévisions à trois heures, Saumos, film en français">
<source src="../assets/synoptique/lecture.mp4" type="video/mp4">
<track kind="chapters" src="../assets/synoptique/chapitres.vtt" srclang="fr" label="Chapitres">
<track kind="subtitles" src="../assets/synoptique/commentaire-fr.vtt" srclang="fr" label="Commentaire écrit">
</video>

[Film MP4 chapitré](../assets/synoptique/lecture.mp4) · [Notes du formateur](../assets/synoptique/notes-fr.txt) · [Feu de Saumos dans THERRA · AYTdsIBqYKA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AYTdsIBqYKA)

## Du contexte climatique aux cartes de prévision

| Début | Geste de lecture |
|---|---|
| <a id="climat" data-sequence="climat" href="../assets/synoptique/lecture.mp4#t=0">00:00</a> | Comparer trente jours aux mêmes dates de la référence climatique. |
| <a id="blocage" data-sequence="blocage" href="../assets/synoptique/lecture.mp4#t=24">00:24</a> | Localiser l’inversion du gradient de hauteur et suivre sa persistance. |
| <a id="cartes" data-sequence="cartes" href="../assets/synoptique/lecture.mp4#t=60">01:00</a> | Superposer hauteur à 500 hPa, pression au niveau de la mer et température à 850 hPa. |
| <a id="arrivee" data-sequence="arrivee" href="../assets/synoptique/lecture.mp4#t=96">01:36</a> | Suivre la dépression sur huit cartes issues du même cycle. |
| <a id="ensemble" data-sequence="ensemble" href="../assets/synoptique/lecture.mp4#t=132">02:12</a> | Suivre la dispersion des minima de pression, puis compter les membres qui franchissent un seuil. |

**Le point climatique.** À Bordeaux-Mérignac, du 22 juin au 21 juillet, la moyenne des maximales atteint **34,97 °C**, contre **26,65 °C** sur 1991–2020. Il tombe **24,2 mm**, contre **49,45 mm** en moyenne aux mêmes dates. La chaleur et le déficit de pluie décrivent les semaines précédant le feu. À l’échelle européenne, Li et ses collègues montrent que la dorsale atlantique favorise certaines coïncidences estivales de feux dans plusieurs régions. Leur classification porte sur des régimes continentaux. [Valeurs et effectifs au poste](../assets/synoptique/climat.csv) · [Li et al., *Communications Earth & Environment*, 2026](https://www.nature.com/articles/s43247-026-03956-4)

**Quelle forme prend le blocage ?** Une dorsale est un renflement vers le nord des lignes d’égale hauteur à 500 hPa. Pour rechercher un blocage, suivre ce relief atmosphérique pendant plusieurs jours. Dans la reconstruction ERA5T, **380 cases** de la grille atlantique répondent au critère d’inversion du gradient à chacune des cinq dates du 18 au 22 juillet à 12 UTC. Le 24, seules **31 cases** répondent encore au test du jour, toutes à l’ouest de 10° O. Le signal est donc atlantique. L’étiquette « blocage oméga sur Saumos » demanderait aussi de reconnaître la dorsale et les deux dépressions qui l’encadrent, puis de documenter leur persistance. [Carte du 22 juillet](../assets/synoptique/blocage.png) · [Diagnostic par gradients, Tibaldi et Molteni](https://doi.org/10.1034/j.1600-0870.1990.t01-2-00003.x) · [Fiche sur le blocage](blocage.md)

**Que change l’approche d’une dépression ?** Lire d’abord les tirets bleus de **Z500** pour repérer les talwegs, puis les isobares noires pour situer les basses pressions et les zones de fort gradient. Les couleurs de **T850** permettent de suivre l’air plus frais. Dans le contrôle GEFS, la dépression se creuse au nord de l’Europe. Au point girondin (45° N, 1° O), entre 02 et 23 h de Paris, T850 passe de **19,9 à 13,0 °C** et la pression passe de **1009,9 à 1014,3 hPa**. Un creusement au nord peut ainsi coexister avec une hausse de pression sur le feu. Pour dater une bascule sur une lisière, descendre à l’échelle des stations côtières et intérieures. [Carte prévue pour 17 h](../assets/synoptique/situation-17h.png) · [Fiche sur les passages dépressionnaires](passage-depressionnaire.md) · [Lire une bascule](front-froid.md)

## Huit bulletins de trois heures

**Mode de lecture.** Toutes les heures de bulletin et de validité sont en heure de Paris (UTC + 2). Chaque bulletin couvre les trois heures suivantes. L’instant représentatif est choisi à **H + 2** pour coïncider avec une sortie GEFS. Ainsi le bulletin de 15 h examine la fenêtre 15–18 h et la carte valable à 17 h. Les chiffres de pluie portent sur les trois heures **se terminant** à la validité (14–17 h dans cet exemple). Les cartes européennes et toutes les fréquences GEFS viennent du cycle fixe du **24 juillet à 12 UTC**. AROME actualise la lecture locale. Le rejeu sélectionne le cycle de six heures le plus récent initialisé au moins six heures avant le bulletin, une marge pédagogique, l’heure exacte de réception par la cellule étant inconnue.

<!-- BULLETINS -->

| Film · bulletin → validité (Paris) | Cycle AROME (UTC) | Phénomènes à examiner | Prévision à Saumos · vent d’où il vient | Contrôle à effectuer |
|---|---|---|---|---|
| <a id="h00" data-sequence="h00" href="../assets/synoptique/lecture.mp4#t=168">02:48</a> · **00 → 02 h** | 24/07 12 h, +12 h | [![Perturbation](../assets/pictos/depression.svg)](passage-depressionnaire.md) [![Couche nocturne](../assets/pictos/inversion.svg)](inversion.md) [![Panache sec](../assets/pictos/panache.svg)](panache-sec.md)<br>Perturbation · Couche nocturne · Panache sec | 22,1 °C, HR 78 %, 254° à 9,0 km/h, rafale 24,8 km/h | Comparer le vent de surface au profil vertical. Une inversion s’identifie sur la température mesurée en altitude. |
| <a id="h03" data-sequence="h03" href="../assets/synoptique/lecture.mp4#t=205">03:25</a> · **03 → 05 h** | 24/07 18 h, +9 h | [![Perturbation](../assets/pictos/depression.svg)](passage-depressionnaire.md) [![Condensation](../assets/pictos/pyrocu.svg)](pyrocumulus.md) [![Averses](../assets/pictos/pluie.svg)](pluie-mouillante.md)<br>Perturbation · Condensation · Averses | 21,6 °C, HR 81 %, 236° à 10,9 km/h, rafale 27,4 km/h | Relever la CIN et l’altitude de la couche humide au sondage. Guetter un nuage qui se forme dans le prolongement de la fumée. |
| <a id="h06" data-sequence="h06" href="../assets/synoptique/lecture.mp4#t=242">04:02</a> · **06 → 08 h** | 24/07 18 h, +12 h | [![Rupture d’inversion](../assets/pictos/inversion.svg)](inversion.md) [![Thermiques](../assets/pictos/thermiques.svg)](thermiques.md) [![Rafales](../assets/pictos/rafale.svg)](rafales.md)<br>Rupture d’inversion · Thermiques · Rafales | 22,4 °C, HR 79 %, 246° à 12,2 km/h, rafale 31,0 km/h | Suivre la hausse de température, le creusement de la couche mélangée et l’apparition de bouffées de vent en station. |
| <a id="h09" data-sequence="h09" href="../assets/synoptique/lecture.mp4#t=279">04:39</a> · **09 → 11 h** | 25/07 00 h, +9 h | [![Front de brise](../assets/pictos/brises.svg)](brises.md) [![Panache sec](../assets/pictos/panache.svg)](panache-sec.md) [![PyroCu](../assets/pictos/pyrocu.svg)](pyrocumulus.md)<br>Front de brise · Panache sec · PyroCu | 25,5 °C, HR 60 %, 247° à 14,5 km/h, rafale 35,6 km/h | Comparer les directions du Porge, de Saumos et de Mérignac. Chercher une ligne mobile au radar ou dans les cumulus. |
| <a id="h12" data-sequence="h12" href="../assets/synoptique/lecture.mp4#t=317">05:17</a> · **12 → 14 h** | 25/07 00 h, +12 h | [![Rafales](../assets/pictos/rafale.svg)](rafales.md) [![Brandons](../assets/pictos/brandon.svg)](brandons.md) [![PyroCu](../assets/pictos/pyrocu.svg)](pyrocumulus.md)<br>Rafales · Brandons · PyroCu | 27,5 °C, HR 37 %, 251° à 13,0 km/h, rafale 34,6 km/h | Comparer point de rosée mesuré et prévu. Vérifier la condensation sur la colonne et rechercher les foyers déportés au sol. |
| <a id="h15" data-sequence="h15" href="../assets/synoptique/lecture.mp4#t=354">05:54</a> · **15 → 17 h** | 25/07 06 h, +9 h | [![Convergence](../assets/pictos/brises.svg)](brises.md) [![Fusion de colonnes](../assets/pictos/fusion-colonnes.svg)](fusion-colonnes.md) [![PyroCb](../assets/pictos/pyrocb.svg)](pyrocb.md)<br>Convergence · Fusion de colonnes · PyroCb | 25,1 °C, HR 51 %, 294° à 17,4 km/h, rafale 41,8 km/h | Suivre les tours successifs. Une colonne continue qui gagne plusieurs étages, puis une électrisation colocalisée, renforcent le diagnostic. |
| <a id="h18" data-sequence="h18" href="../assets/synoptique/lecture.mp4#t=391">06:31</a> · **18 → 20 h** | 25/07 06 h, +12 h | [![Sortie d’orage](../assets/pictos/densite.svg)](front-rafales.md) [![Sortie du pyroCb](../assets/pictos/outflow.svg)](sortie-pyroconvective.md) [![Foudre](../assets/pictos/foudre.svg)](foudre.md)<br>Sortie d’orage · Sortie du pyroCb · Foudre | 22,4 °C, HR 70 %, 304° à 16,1 km/h, rafale 43,6 km/h | Remonter le front de rafales jusqu’à sa cellule. Croiser heures radar, direction du vent, refroidissement et réseau de foudre. |
| <a id="h21" data-sequence="h21" href="../assets/synoptique/lecture.mp4#t=428">07:08</a> · **21 → 23 h** | 25/07 12 h, +9 h | [![Pluie au sol](../assets/pictos/pluie.svg)](pluie-mouillante.md) [![Rafales](../assets/pictos/rafale.svg)](rafales.md) [![Reprises](../assets/pictos/panache.svg)](panache-sec.md)<br>Pluie au sol · Rafales · Reprises | 20,6 °C, HR 78 %, 294° à 13,4 km/h, rafale 33,8 km/h | Comparer les cumuls de plusieurs pluviomètres aux contours actifs et aux points chauds. Mesurer de nouveau le vent après l’averse. |

<!-- /BULLETINS -->

Le catalogue complet ci-dessous permet de rouvrir des branches moins prioritaires. Pour le bulletin de 15 h, par exemple, une convergence et une fusion de colonnes pourraient soutenir une ascendance. Avant de retenir un pyroCb, vérifier la continuité avec les foyers, l’approfondissement de l’écho et la structure nuageuse au satellite. Une bascule venue d’un orage extérieur reste une autre explication à tester sur les stations.

## Quelles probabilités peut-on lire ?

![Proportion des membres GEFS remplissant chacun des quatre critères, de 02 à 23 h de Paris.](../assets/synoptique/ensemble.png)

**Dépression.** Chaque membre fournit la pression minimale dans la fenêtre 57–68° N, 18° O–14° E. Le critère est « au moins une maille sous 985 hPa ». À 05 h, **8/31** membres le remplissent, puis **29/31** à 08 h. Les traits relient les positions minimales de chaque membre lorsqu’elles sont à l’intérieur de la fenêtre. Un minimum sur le bord compte pour le seuil de pression mais interrompt le tracé. Deux centres peuvent se relayer d’une échéance à l’autre. [Trajectoires prévues](../assets/synoptique/trajectoires.png)

**Instabilité et pluie en Gironde.** À **17 h**, **12/31 membres (39 %)** atteignent **500 J/kg de CAPE** sur la maille 45° N, 1° O. **0/31** y atteignent **1 mm de précipitations entre 14 et 17 h**. La CAPE est celle du champ GEFS « 180–0 hPa au-dessus du sol ». L’activation dépend aussi du profil d’inhibition, de la convergence, de la puissance du feu et de la dilution du panache. Les 39 % quantifient le franchissement du critère de CAPE à cette maille. Pour attribuer une probabilité de pyroCb, il faudrait un modèle reliant environnement et activité du feu à des cas confirmés, puis une validation indépendante. Pour une pluie mouillante, il faudrait connaître le cumul reçu sur le périmètre et la réponse du combustible. [Membres et valeurs originales](../assets/synoptique/membres.csv) · [Guide ECMWF des fréquences d’ensemble](https://confluence.ecmwf.int/pages/viewpage.action?pageId=367526993)

**Bascule du vent.** On compare les directions de provenance du vent à 10 m aux deux extrémités de l’intervalle de trois heures, sur la même maille GEFS. Un membre compte si le changement absolu atteint 45° et si le vent atteint 3 m/s aux deux instants. Cette dernière condition écarte les changements de direction peu interprétables par vent faible. Une rotation survenue entre les deux sorties puis revenue à la direction initiale peut échapper au calcul. L’origine frontale, convective ou côtière s’établit ensuite avec les cartes et les stations.

<!-- FREQUENCES -->

| Validité (Paris) | Minimum < 985 hPa · Nord-Europe | CAPE ≥ 500 J/kg · Gironde | Pluie ≥ 1 mm en 3 h · Gironde | Bascule ≥ 45° en 3 h · Gironde |
|---|---|---|---|---|
| 02 h | 0/31 (0 %) | 1/31 (3 %) | 4/31 (13 %) | 0/31 (0 %) |
| 05 h | 8/31 (26 %) | 23/31 (74 %) | 0/31 (0 %) | 0/31 (0 %) |
| 08 h | 29/31 (94 %) | 28/31 (90 %) | 0/26 (0 %) | 0/31 (0 %) |
| 11 h | 30/31 (97 %) | 27/31 (87 %) | 0/31 (0 %) | 0/31 (0 %) |
| 14 h | 30/31 (97 %) | 16/31 (52 %) | 2/31 (6 %) | 4/31 (13 %) |
| 17 h | 31/31 (100 %) | 12/31 (39 %) | 0/31 (0 %) | 4/31 (13 %) |
| 20 h | 31/31 (100 %) | 11/31 (35 %) | 0/30 (0 %) | 3/31 (10 %) |
| 23 h | 31/31 (100 %) | 4/31 (13 %) | 0/31 (0 %) | 1/31 (3 %) |

<!-- /FREQUENCES -->

**Dénominateurs.** Le contrôle et les 30 perturbations GEFS ont le même poids ici. Le nombre de membres disponibles est affiché pour chaque critère. Lorsque la précipitation est fournie sur six heures, on soustrait le cumul des trois premières heures du même membre et du même cycle. Six différences légèrement négatives sont conservées dans la colonne de contrôle et exclues de la fréquence de pluie (cinq à 08 h, une à 20 h). Les seuils de 500 J/kg, 1 mm et 985 hPa, ainsi que le critère de bascule, servent à l’exercice. La grille de 0,5° représente une région beaucoup plus large que la lisière. L’évaluation de la fiabilité d’un pourcentage demande une série de prévisions et d’observations indépendantes. [Valeurs, unités, plages GRIB et empreintes](../assets/synoptique/inventaire_gefs.csv)

## Passer les 31 phénomènes en revue

Les lettres désignent des choix d’analyse faits pour ce cas. **P** indique l’un des trois phénomènes travaillés dans le bulletin, **C** une branche conditionnelle et **·** une entrée laissée en retrait à cette heure. Pour les phénomènes liés au relief, la colonne de droite explique le choix géographique. Chaque intitulé mène à sa fiche.

<!-- CATALOGUE -->

### Vent, masses d’air et couche limite

| Phénomène | 00 | 03 | 06 | 09 | 12 | 15 | 18 | 21 | Condition à vérifier |
|---|---|---|---|---|---|---|---|---|---|
| ![](../assets/pictos/depression.svg) [Passage dépressionnaire, secteur sec, ligne sèche](passage-depressionnaire.md) | **P** | **P** | C | C | C | C | C | C | Lire le creux de pression et l’évolution de la masse d’air sur plusieurs cartes. |
| ![](../assets/pictos/blocage.svg) [Blocage, advection chaude et sèche, retour des pluies](blocage.md) | · | · | · | · | · | · | · | · | Contexte antérieur sur l’Atlantique. Suivre la persistance du gradient de Z500 et sa position. |
| ![](../assets/pictos/front.svg) [Front froid, bascule rapide](front-froid.md) | · | · | C | C | C | C | C | C | Vérifier le contraste de masse d’air et sa cohérence spatiale autour de la bascule. |
| ![](../assets/pictos/rafale.svg) [Rafales fortes et mélange vertical](rafales.md) | C | C | **P** | C | **P** | C | C | **P** | Comparer le profil de vent, le mélange et les rafales de station. |
| ![](../assets/pictos/jet.svg) [Jet de basses couches et cisaillement](jet.md) | C | C | C | · | · | · | · | · | Chercher un maximum de vent dans le profil avant d’évoquer un jet ou son rabattement. |
| ![](../assets/pictos/thermiques.svg) [Convection sèche de couche limite, thermiques et rouleaux](thermiques.md) | · | · | **P** | C | C | C | · | · | Chercher une couche mélangée croissante et des alignements de cumulus. |
| ![](../assets/pictos/inversion.svg) [Inversion, rupture de l’inversion et dessèchement nocturne en altitude](inversion.md) | **P** | C | **P** | C | · | · | · | C | Mesurer la stabilité près du sol et son évolution après le lever ou le coucher du soleil. |
| ![](../assets/pictos/brises.svg) [Front de brise, rencontre de brises et brise de vallée](brises.md) | · | · | C | **P** | C | **P** | C | · | Établir la pénétration du flux maritime par un transect côte–intérieur et les lignes de convergence. |

### Relief et écoulements sous le vent

| Phénomène | 00 | 03 | 06 | 09 | 12 | 15 | 18 | 21 | Condition à vérifier |
|---|---|---|---|---|---|---|---|---|---|
| ![](../assets/pictos/col.svg) [Canalisation, vent de col ou de vallée](col.md) | · | · | · | · | · | · | · | · | Le secteur suivi est une plaine littorale sans col canalisant le flux à cette échelle. |
| ![](../assets/pictos/foehn.svg) [Vent descendant, foehn et onde de montagne](foehn.md) | · | · | · | · | · | · | · | · | Le secteur suivi se trouve à distance d’un versant sous le vent susceptible de porter un foehn local. |
| ![](../assets/pictos/ressaut.svg) [Ressaut hydraulique, décollement et rotor sous le vent](ressaut.md) | · | · | · | · | · | · | · | · | Il faudrait une barrière et une couche favorable au ressaut dans le secteur suivi. |
| ![](../assets/pictos/lateral.svg) [Propagation latérale sous le vent d’une crête](lateral.md) | · | · | · | · | · | · | · | · | La propagation latérale sous une crête exige une crête et un versant exposé. |
| ![](../assets/pictos/ravin.svg) [Embrasement accéléré en ravin](ravin.md) | · | · | · | · | · | · | · | · | La géométrie de ravin nécessaire au tirage accéléré est absente du secteur étudié. |

### Convection alimentée par le feu

| Phénomène | 00 | 03 | 06 | 09 | 12 | 15 | 18 | 21 | Condition à vérifier |
|---|---|---|---|---|---|---|---|---|---|
| ![](../assets/pictos/appel.svg) [Appel d’air et convergence au front](appel-air.md) | · | · | C | C | C | C | C | · | Vérifier des vents convergeant vers le front depuis plusieurs positions. |
| ![](../assets/pictos/pulsation.svg) [Pulsations et turbulence des flammes](pulsations.md) | · | · | · | C | C | C | C | · | Une vidéo rapprochée du front peut documenter les bouffées de flamme. |
| ![](../assets/pictos/panache.svg) [Panache sec, ascendance et entraînement d’air ambiant](panache-sec.md) | **P** | C | C | **P** | C | C | C | **P** | Le feu actif peut former une colonne sèche ; tracer sa continuité avec la source. |
| ![](../assets/pictos/pyrocu.svg) [Condensation et pyrocumulus](pyrocumulus.md) | · | **P** | C | **P** | **P** | C | C | · | Vérifier une base nuageuse attachée à la fumée et sa persistance. |
| ![](../assets/pictos/pyrocb.svg) [Pyroconvection humide profonde et pyroCb](pyrocb.md) | · | C | · | C | C | **P** | C | · | Exiger continuité avec le feu, croissance profonde et indices satellitaires ou électriques concordants. |
| ![](../assets/pictos/fusion-colonnes.svg) [Regroupement de colonnes et combustion simultanée sur une grande profondeur](fusion-colonnes.md) | · | · | · | C | C | **P** | C | · | Deux sources thermiques puis une ascendance commune demandent des vues successives. |

### Descentes d’air, orages et précipitations

| Phénomène | 00 | 03 | 06 | 09 | 12 | 15 | 18 | 21 | Condition à vérifier |
|---|---|---|---|---|---|---|---|---|---|
| ![](../assets/pictos/virga.svg) [Rafale descendante sèche, souvent sous virga](virga.md) | · | · | · | C | C | C | C | · | Chercher des précipitations en altitude surmontant une sous-couche sèche. |
| ![](../assets/pictos/microburst.svg) [Rafale descendante humide](microburst-humide.md) | · | · | · | · | C | C | C | C | Chercher un noyau précipitant, puis une divergence localisée et une rafale au sol. |
| ![](../assets/pictos/densite.svg) [Courant de densité, front de rafales et système orageux extérieur](front-rafales.md) | · | · | · | C | C | C | **P** | C | Dater une ligne de rafales et la relier à l’orage extérieur éventuellement à l’origine du signal. |
| ![](../assets/pictos/outflow.svg) [Descendances et écoulement sortant d’une cellule issue du feu](sortie-pyroconvective.md) | · | · | · | · | C | C | **P** | C | Relier la descente au noyau issu du feu et vérifier son arrivée au sol. |
| ![](../assets/pictos/foudre.svg) [Foudre d’orage et foudre produite par le feu](foudre.md) | · | C | · | C | C | C | **P** | C | Associer les décharges à la cellule suivie dans le même secteur et la même fenêtre. |
| ![](../assets/pictos/pluie.svg) [Pluie mouillante et interruption de croissance](pluie-mouillante.md) | C | **P** | C | C | C | C | C | **P** | Une quantité mouillante dépend du cumul reçu sur le périmètre et de l’état du combustible. |

### Rotation et propagation discontinue

| Phénomène | 00 | 03 | 06 | 09 | 12 | 15 | 18 | 21 | Condition à vérifier |
|---|---|---|---|---|---|---|---|---|---|
| ![](../assets/pictos/vortex.svg) [Tourbillon de feu et vortex de grande intensité](vortex-feu.md) | · | · | · | · | C | C | C | · | Une rotation organisée exige Doppler et imagerie concordante à plusieurs instants. |
| ![](../assets/pictos/rouleaux.svg) [Rouleaux horizontaux liés au feu](rouleaux-feu.md) | · | · | · | C | C | C | C | · | Des structures longitudinales répétées dans les flammes ou la fumée exigent une vue adaptée. |
| ![](../assets/pictos/brandon.svg) [Soulèvement et transport de brandons](brandons.md) | · | · | C | C | **P** | C | C | C | Rechercher des particules transportées puis des foyers sous le vent du front. |
| ![](../assets/pictos/sautes.svg) [Pluie de brandons, sautes multiples et coalescence](sautes-multiples.md) | · | · | · | C | C | C | C | C | Vérifier au sol des départs séparés dans l’axe du transport des brandons. |
| ![](../assets/pictos/jonction.svg) [Jonction de fronts](jonction-fronts.md) | · | · | · | C | C | C | C | · | Comparer des contours datés pour établir le rapprochement de deux fronts actifs. |
| ![](../assets/pictos/ombrage.svg) [Ombrage par les fumées et rétroaction sur le mélange](ombrage-fumees.md) | · | · | · | C | C | C | C | · | Comparer rayonnement et température sous la fumée et hors de son ombre. |


<!-- /CATALOGUE -->

## Vérifier et réviser le scénario

| Début | Exercice |
|---|---|
| <a id="verifier" data-sequence="verifier" href="../assets/synoptique/lecture.mp4#t=465">07:45</a> | Comparer la prévision à la bonne station, puis dater la convection avec le radar et la foudre. |
| <a id="transmettre" data-sequence="transmettre" href="../assets/synoptique/lecture.mp4#t=501">08:21</a> | Refaire le bulletin de 15 h avec un critère mesurable qui ferait réviser chaque scénario. |

**À grande échelle, comparer les mêmes points.** À 14 h, au point 45° N, 1° O, le contrôle GEFS prévoyait **15,1 °C à 850 hPa et 1 011,6 hPa** au niveau de la mer. La reconstruction ERA5T y donne **13,4 °C et 1 010,6 hPa**. Le modèle avait anticipé le refroidissement, avec un air encore trop chaud à cette échéance. [Champs de reconstruction](../assets/synoptique/analyses.npz) · [Champs du contrôle](../assets/synoptique/cartes_gefs.npz)

**À 14 h, la station change la lecture locale.** Sur la maille de Bordeaux-Mérignac, AROME prévoyait **28,4 °C**, **44 %** d’humidité et un vent de **235°**. La station mesure **21,6 °C**, **92 %**, un vent de **160°** et **1,4 mm** dans l’heure. Les mesures situent une poche d’air humide que le bulletin rendait mal à cet endroit. La réponse utile consiste à examiner la position des échos et la chronologie des stations voisines avant de déplacer le secteur exposé. À 17 h, Mérignac mesure **27,1 °C et 54 %**. [Huit observations de Mérignac](../assets/synoptique/station.csv) · [Six mailles AROME par bulletin](../assets/synoptique/arome.csv)

**Au-dessus du feu, le niveau de preuve change aussi.** Le sondage nocturne de Mérignac donne **1 513 J/kg de CAPE de surface** et **−218 J/kg de CIN**. Sur l’ascension diffusée du 25 à 11 h 15 UTC, les mesures s’arrêtent à 724 hPa. Ce profil renseigne les basses couches et laisse la CAPE profonde indéterminée. En soirée, le plus haut centre radar retenu à 10 dBZ passe de **6,75 km à 18 h 45** à **10,93 km à 19 h 25**. Une première détection électrique est relevée à **19 h 01 min 26 s** dans le disque de 12 km surveillé depuis 16 h. La chronologie instrumentale étaye ainsi la branche profonde formulée plus tôt. [Sondage nocturne](sondage-saumos-25-nuit.md) · [Ascension de milieu de journée](sondage-saumos-25.md) · [Rejeu du radar et contrôles natifs](lire-radar.md#momuy)

<script defer src="../assets/emagramme/chapitres.js"></script>

## Données et reproduction

- **Prévision synoptique et ensemble.** NOAA/NCEP, GEFS, fichiers GRIB2 de 0,5° du 24 juillet 2026 à 12 UTC. Les objets sélectionnés étaient archivés au plus tard à **16 h 02 min 32 s UTC le 24**, avant le premier bulletin. Le jeu pédagogique conserve 248 combinaisons membre–validité, les huit cartes du membre de contrôle et l’inventaire des 1 349 champs extraits. [Archive exacte NOAA sur S3](https://noaa-gefs-pds.s3.amazonaws.com/?list-type=2&prefix=gefs.20260724%2F12%2Fatmos%2Fpgrb2ap5%2F) · [Documentation NCEP](https://www.nco.ncep.noaa.gov/pmb/products/gens/)
- **Prévision locale et observations.** Météo-France produit AROME-France HD et les observations de Bordeaux-Mérignac. Les prévisions ponctuelles ont été téléchargées par cycle via Open-Meteo Single Runs. Les observations quotidiennes et horaires proviennent des archives climatologiques de Gironde. [Requêtes exactes, archives et empreintes](../assets/synoptique/sources_retex.csv) · [Archives horaires de Météo-France](https://www.data.gouv.fr/datasets/donnees-climatologiques-de-base-horaires)
- **Reconstruction de la circulation.** ECMWF pour le Copernicus Climate Change Service, copie ERA5T distribuée via ARCO-ERA5 sur Google Cloud. Le diagnostic utilise les champs à 12 UTC sur une grille de 0,5°. À chaque case de la fenêtre on compare Z500 à 15° de latitude au nord et au sud. On exige un gradient sud positif et un gradient nord inférieur à −10 m par degré. Les cases comptées sont des échantillons de grille, d’aires variables avec la latitude. Le fond de carte est de Natural Earth. [Données d’altitude](https://doi.org/10.24381/cds.bd0915c6) · [Pression de surface](https://doi.org/10.24381/cds.adbb2d47) · [Natural Earth](https://www.naturalearthdata.com/)

[Scripts d’extraction, scénario et rendu Manim](https://github.com/filippi/analyst-lectures/tree/main/animations/synoptique) · [Outils de prévision](prevision.md)
