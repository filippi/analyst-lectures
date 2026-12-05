# Instruments, mesures et produits

Pour étudier un incendie, ouvrir sa fiche dans **Tabula Caloris**. Associer le nom usuel du feu à l’identifiant unique de cette fiche. Cet identifiant désigne un ensemble de points chauds proches dans l’espace et dans le temps. À Saumos, on peut ainsi poser une question précise à deux instruments très différents. Où le satellite détecte-t-il de l’activité au sol, et jusqu’à quelle altitude le radar détecte-t-il des particules au-dessus de ce secteur ? [Carte des événements](https://forefire.univ-corse.fr/tabula-caloris/index.html?view=map) · [Fiche de Saumos](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA)

<a id="tabula-caloris"></a>

## Ouvrir et suivre un événement dans Tabula Caloris

1. **Repérer une nouvelle activité thermique.** Sur la carte, sélectionner la période et le secteur. Examiner l’heure d’acquisition, le capteur et les détections précédentes. Une première détection date le premier signal visible par ce capteur. Un passage tardif, un nuage ou une source chaude industrielle peuvent changer son interprétation.
2. **Identifier le regroupement.** Ouvrir la fiche de l’amas de points (*cluster*). Consigner ensemble le nom usuel du feu, l’identifiant Tabula Caloris et le lien de la fiche. À la prochaine acquisition, vérifier si les points prolongent l’activité suivie ou dessinent un foyer distinct. Si deux regroupements fusionnent, conserver la correspondance entre leurs clés.
3. **Rattacher les autres informations.** Utiliser cette référence dans la chronologie de l’analyse. Pour un volume radar, un sondage, une observation de lisière ou un calcul de prévision, consigner la source, le secteur et l’heure UTC. Un sondage en amont peut documenter l’air qui alimente le feu alors qu’un sommet radar se décale sous le vent. Préciser le lien physique qui justifie chacun de ces rapprochements.

**Exemple vérifiable · Saumos, Gironde, juillet 2026.** La référence historique `87184dc05ffffff_8201a9964400` est signalée comme fusionnée par l’archive. La clé de destination est `87184ddb0ffffff_8201a9828000`, affichée sous la forme courte **AYTdsIBqYKA**. Cette fiche permet de reprendre le même événement d’une séance à la suivante. Pour le 24 juillet, le chapitre sur le pyroCu fournit le sondage et l’imagerie à examiner à côté des points chauds. [Fiche événement](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA) · [Correspondance des clés dans l’archive publique](https://forefire.univ-corse.fr/tabula-caloris/stfyhotspot.php?api=resolve&key=87184dc05ffffff_8201a9964400&db=ARCH) · [Rejeu du 24 juillet](panache-pyrocu.md)

Dans THERRA, ouvrir Saumos avec la clé [AYTdsIBqYKA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AYTdsIBqYKA). Les deux identifiants, les dates et les secteurs des autres cas figurent dans le [répertoire des feux](feux-therra.md).

<a id="satellites"></a>

## Satellite · du rayonnement au feu suivi

*Thermique* désigne une gamme de longueurs d’onde. *Géostationnaire* et *défilant* décrivent l’orbite. L’imageur FCI de Meteosat observe fréquemment un même secteur, ce qui aide à dater une reprise. Un passage de VIIRS en orbite polaire peut séparer des foyers proches grâce à une empreinte au sol plus fine. Pour comparer deux vues, conserver l’heure de chacune, la dimension des pixels et la couverture nuageuse. [EUMETSAT, produits MTG-FCI](https://user.eumetsat.int/resources/user-guides/mtg-fci-l2-fir-data-guide) · [NASA FIRMS, produits de feu actif](https://firms.modaps.eosdis.nasa.gov/active_fire/)

| Étape de lecture | Ce que l’on obtient | Question à poser |
|---|---|---|
| **Mesure instrumentale** | L’imageur mesure le rayonnement dans plusieurs bandes. Après étalonnage et géolocalisation, on dispose notamment de radiances par pixel. Le visible renseigne sur la forme du panache de jour, l’infrarouge sur le rayonnement du sol ou du sommet nuageux selon la scène. | Le capteur voit-il le foyer à travers l’atmosphère, ou surtout un nuage qui le masque ? |
| **Premier produit · point chaud et FRP** | L’algorithme détecte une anomalie thermique. Pour un pixel de feu valide, la puissance radiative du feu (*Fire Radiative Power*, **FRP**, en MW) est estimée à partir de l’excès de radiance dans le moyen infrarouge par rapport au fond local, en tenant compte de la surface du pixel. La qualité de l’estimation dépend notamment du fond, des nuages et de la saturation du capteur. | Le produit fournit-il une détection seule ou aussi une FRP et son incertitude ? Une lacune de mesure laisse l’activité inconnue. |
| **Deuxième produit · événement Tabula Caloris** | Des points chauds successifs sont regroupés et identifiés dans le temps. La fiche permet de retrouver les acquisitions, de suivre les reprises par secteur et de lire l’évolution de l’activité radiative à l’échelle de l’événement. | S’agit-il d’une extension du groupe connu, d’un foyer voisin ou d’une reprise de visibilité ? Vérifier sur les images et, si possible, sur le terrain. |

Ces deux niveaux décrivent la progression de l’analyse dans le cours. Les distributeurs conservent leurs propres niveaux de traitement. Ainsi, le produit **FCI L2 FIR** classe les pixels selon la présence probable d’un feu, tandis que le **MTG FRP-Pixel** du LSA SAF fournit une puissance radiative. Additionner les FRP de pixels distincts d’une même acquisition donne une estimation de la puissance radiative détectée à cet instant. Une enveloppe de points ou son déplacement entre deux vues reste une approximation spatiale, à comparer aux contours de terrain. [LSA SAF, MTG Fire Radiative Power](https://lsa-saf.eumetsat.int/en/data/products/fire-products/mtfrp/) · [EUMETSAT, FCI L2 FIR](https://user.eumetsat.int/resources/user-guides/mtg-fci-l2-fir-data-guide) · [Paugam et al., prépublication sur le suivi par événements FET](https://arxiv.org/abs/2606.06016)

<a id="radar-et-foudre"></a>

## Radar · suivre la montée du panache

[Film de formation · Lire un volume radar de feu](lire-radar.md). Rejouer le 25 juillet à Saumos, tour par tour, puis comparer Z, Doppler, ρHV et sommet d’écho.

Le radar émet des impulsions et reçoit le signal rétrodiffusé par les particules. À chaque distance, azimut et élévation, le traitement fournit notamment la réflectivité horizontale **Z** (dBZ), la vitesse Doppler radiale, la réflectivité différentielle **ZDR** (dB) et le coefficient de corrélation **ρHV**. Pour suivre un feu, commencer par localiser les échos par rapport aux points chauds et au vent en altitude, puis comparer les balayages successifs. [Observations polarimétriques de panaches, Aydell et Clements](https://journals.ametsoc.org/view/journals/mwre/149/5/MWR-D-20-0198.1.xml)

| Produit à lire | Comment l’obtenir ou le lire | Ce qui peut tromper |
|---|---|---|
| **Sommet d’écho (*echo top*) et chronogramme** | Sur plusieurs élévations, relever l’altitude du plus haut écho associé à la colonne qui dépasse un seuil de Z annoncé. Répéter à chaque volume et tracer la hauteur en fonction de l’heure. Garder le même seuil, le même référentiel vertical et l’emprise suivie. | Portée, épaisseur du faisceau et angles manquants limitent la précision. Si le dernier faisceau disponible contient encore un écho, on dispose d’une borne inférieure. Le radar voit les diffuseurs détectables, dont des cendres. Le sommet nuageux peut être ailleurs. |
| **Réflectivité différentielle et corrélation** | ZDR compare les réflectivités horizontale et verticale dans le même volume. La lire avec Z et ρHV. Une zone de diffuseurs hétérogènes reliée au foyer sur plusieurs vues appuie l’hypothèse de cendres ou de débris. | Les mélanges de précipitations et de débris, le bruit et des cibles biologiques peuvent donner des signatures ambiguës. La seule valeur de ρHV ne permet pas de classer un pixel comme fumée. |
| **Évolution entre deux volumes** | Pour savoir ce qui monte, se déplace ou s’affaiblit, comparer Z à altitude commune ou les sommets à seuil constant. Dater l’intervalle entre les volumes. | Une différence dans le temps décrit une évolution. ZDR, lui, compare deux polarisations au même instant. Un écho qui se déplace peut laisser un déficit à son ancienne position sans avoir perdu d’intensité. |

Pour examiner une **convergence ou une rotation**, lire la différence de vitesse Doppler entre des volumes voisins en tenant compte de la direction du faisceau. Un couple de vitesses radiales opposées mérite un contrôle aux autres élévations et, si la géométrie le permet, depuis un deuxième radar.

**Produits feu à développer.** Un masque de panache pourrait associer les échos contigus d’un volume à un événement Tabula Caloris, puis les suivre au volume suivant. Le rattachement utiliserait le foyer, la direction de transport et la cohérence polarimétrique. Une vue 3D de ce masque avec ses coupes verticales montrerait les noyaux successifs, les cellules pluvieuses voisines et les zones hors couverture. Pour valider ces produits avant usage, confronter les contours à des annotations indépendantes, aux vues satellite et aux photos orientées. Inclure des journées sans panache détectable pour mesurer les fausses associations. Des travaux publiés permettent déjà de tester ce principe. [Identification automatique de panaches en bande S](https://www.sciencedirect.com/science/article/pii/S0169809526001778)

<a id="depuis-le-terrain"></a>

## Terrain, radiosondage et foudre

| Instrument ou source | Signal d’origine | Produit utile pour le feu et limite de lecture |
|---|---|---|
| Œil, appareil photo, caméra | Vue du foyer, du bord de la colonne ou du ciel, depuis un lieu donné. | Séquence datée et orientée, avec secteur de lisière et repères du paysage. Un second angle aide à séparer un nuage en arrière-plan d’un bourgeonnement dans le panache. |
| Station météorologique | Séries de vent, température, humidité et pression au site du capteur. | Courbe de rafale ou de bascule et, à partir de température et d’humidité simultanées, déficit de pression de vapeur (VPD). Documenter exposition, hauteur et intervalle de calcul. Une rafale étroite peut passer entre deux stations. |
| Radiosonde | Pression, température, humidité et positions successives du ballon, dont on déduit le vent. | Profil thermodynamique et de vent, hauteur des couches sèches ou humides, inhibition convective (CIN) pour une parcelle spécifiée. Conserver heure réelle du lâcher et dérive du ballon. Un profil ambiant décrit l’air disponible pour le feu. |
| Réseau de foudre au sol ou imageur spatial LI | Signaux électromagnétiques aux stations du réseau, ou impulsions lumineuses détectées depuis l’espace. | Localisations et chronologie de l’activité électrique selon la définition du produit. Comparer à l’écho et au sommet nuageux en tenant compte de la couverture et de la parallaxe satellitaire. L’attribution d’un nouvel allumage exige un constat au sol. |

[Observation des nuages *flammagenitus*, OMM](https://cloudatlas.wmo.int/en/flammagenitus.html) · [Radiosondages, NWS](https://www.weather.gov/upperair/factsheet) · [Instruments MTG, EUMETSAT](https://www.eumetsat.int/meteosat-third-generation) · [Cas de courant de densité à Pedrógão Grande](bibliographie.md#r26)

**THERRA** · [Pedrógão Grande · A5BFmoBZRTI](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=A5BFmoBZRTI).

## SHARPpy · lire une ascension observée

[Voir le film « Lire un émagramme pour analyser un feu »](lire-emagramme.md). Suivre les isothermes, choisir une parcelle, puis confronter le scénario de convection à une observation de la colonne.

Le ballon mesure le profil vertical. **SHARPpy** en dérive le diagramme thermodynamique, l’hodographe, les énergies CAPE, CIN et DCAPE, les niveaux de condensation et de convection libre et les cisaillements. Commencer par vérifier où et quand le ballon est parti, puis examiner les couches manquantes et comparer les parcelles de surface et de couche mélangée. À Pedrógão Grande, le sondage de Lisbonne fournit le contexte de la convection avant le passage des rafales observées au feu. [Profils et méthode](radiosondages.md) · [Exercice de Lisbonne](sondage-pedrogao.md) · [Blumberg et al., 2017](https://doi.org/10.1175/BAMS-D-15-00309.1)

<a id="modèles-et-simulations"></a>

Une fois l’activité repérée, les observations initialisent et vérifient les scénarios. Le choix de l’outil dépend alors du phénomène, de la taille du secteur et du délai de décision. [Choisir un outil de prévision](prevision.md)
