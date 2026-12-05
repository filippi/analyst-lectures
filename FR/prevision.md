# Prévoir l’évolution d’un feu

Une nouvelle activité apparaît sur la fiche Tabula Caloris. L’analyste doit répondre à trois questions. Quel vent va arriver sur le secteur ? Où la lisière peut-elle se trouver dans une heure sous ce vent ? Le feu peut-il lui-même modifier assez le vent pour changer cette trajectoire ? Chacune appelle un calcul différent.

[Rejouer les huit bulletins du 25 juillet à Saumos](lire-situation-synoptique.md). Comparer les scénarios GEFS, le vent local AROME et les phénomènes à vérifier avec les instruments.

## Choisir le modèle et l’échelle

Les distances et les délais ci-dessous sont des **ordres de grandeur pour choisir une vue et une échéance**. La taille du domaine étudié, le pas de maille du calcul et la précision d’une prévision sont trois choses distinctes.

| Question | Outil et entrées | Où et quand regarder ? |
|---|---|---|
| **Quel temps va atteindre le feu ?** | Prévision atmosphérique seule. Une carte synoptique situe le talweg ou le front. Un modèle à aire limitée comme AROME précise le vent, les profils d’humidité, la convection ambiante et la plage horaire d’une bascule. Vérifier le scénario contre les stations et les sondages. | Plusieurs centaines de kilomètres et un à quelques jours pour le contexte. Puis quelques dizaines de kilomètres autour du feu et en amont pour les prochaines heures. Une brise ou un orage extérieur peuvent affecter le feu sans être produits par lui. |
| **Où ira la lisière si le vent prévu se vérifie ?** | **ForeFire en mode non couplé.** Initialiser le front avec un contour daté, renseigner relief et combustible et imposer un vent qui peut varier dans l’espace et le temps. Comparer deux scénarios de direction ou d’heure de bascule. Les isochrones donnent les positions successives calculées de la lisière. | Du flanc actif aux quelques kilomètres situés sous le vent, pour les prochaines dizaines de minutes à quelques heures. La précision dépend du contour initial, du vent imposé et de la loi de propagation. |
| **Le panache modifiera-t-il le vent qui entraîne le feu ?** | **ForeFire couplé à Meso-NH.** Le front libère des flux de chaleur et d’humidité dans l’atmosphère. Le modèle atmosphérique calcule la réponse du vent et renvoie le vent modifié au modèle de feu. Cette rétroaction permet d’étudier une convergence vers la colonne, son inclinaison ou une propagation modifiée par le feu. | À la lisière et dans les basses couches, puis sur toute la hauteur du panache et sous le vent, pendant les minutes à quelques heures qui suivent. Choisir un domaine assez profond pour le phénomène visé. Pour la convection humide, il faut aussi représenter la condensation et la microphysique nuageuse. |

[ARPEGE et AROME, Météo-France](https://education.meteofrance.fr/meteo-a-z/les-modeles-de-prevision-meteo) · [ForeFire, code et exemples](https://github.com/forefireAPI/forefire) · [Couplage et flux échangés, Meso-NH](https://mesonh.cnrs.fr/wildfire/) · [Évaluation sur l’expérience instrumentée FireFlux](https://www.sciencedirect.com/science/article/pii/S1540748912003148)

## Exercice · une bascule et deux scénarios de lisière

1. **Fixer le départ.** Ouvrir la fiche d’événement. Enregistrer son identifiant et l’heure UTC du dernier contour connu. Si l’on doit initialiser le feu à partir de points chauds, signaler les portions du front dont la position reste incertaine. Relever le cycle météo, ses heures de validité et l’heure à laquelle le résultat du calcul devient disponible. [Fiche à explorer pour Saumos](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA)
2. **Isoler l’effet du vent prévu.** Avec le même contour initial, comparer deux trajectoires ForeFire sous vent imposé, l’une avec la bascule à l’heure prévue, l’autre avec une bascule plus tardive. Repérer le flanc qui diverge entre les deux trajectoires et l’heure à laquelle une station en amont pourrait départager les scénarios.
3. **Tester la rétroaction du feu.** Si l’hypothèse porte sur un appel d’air vers le panache, comparer une simulation couplée à une simulation sans rétroaction en gardant aussi proches que possible relief, état atmosphérique et feu initial. Examiner le vent près de la lisière, puis une coupe traversant la colonne. Comparer cette différence calculée avec les observations disponibles. [Exemple illustré de calculs ForeFire couplé et non couplé, Université de Corse](https://ricerca.universita.corsica/article.php?id_art=2140&id_rub=572)
4. **Vérifier à l’heure de validité.** Confronter la bascule aux stations et les isochrones aux contours datés. Pour la colonne, comparer la structure simulée aux images satellite et aux coupes radar en précisant ce que chaque capteur détecte. Une trajectoire de lisière correcte peut résulter de compensations d’erreurs et laisse ouverte la validation du mécanisme atmosphérique. [Produits d’observation](instruments.md) · [Étude couplée de Waroona](bibliographie.md#r55)

<a id="chaleur-ensemble"></a>

## Exercice synoptique · du signal régional au maximum local

Le 13 juillet 2022 à 00 UTC, vous préparez un briefing sur la chaleur attendue six jours plus tard en Europe occidentale. Ouvrir la figure de l’ECMWF sur le dépassement du 99ᵉ percentile. Masquer d’abord les observations à gauche. Où l’ensemble place-t-il un épisode inhabituel ? Le seuil de la carte est le 99ᵉ percentile de la climatologie **du modèle** à chaque point. La couleur donne la probabilité prévue de dépasser ce seuil. [Cartes et prévisions horaires originales, Magnusson et al.](https://www.ecmwf.int/en/newsletter/173/news/predicting-heat-over-western-europe-summer-2022)

1. **À J − 6, tracer le secteur exposé.** Comparer le signal sur la péninsule Ibérique, la France et le Royaume-Uni. Révéler les stations pour vérifier l’emprise atteinte le 19 juillet. La carte des observations emploie la climatologie des stations.
2. **Avec le cycle du 17 juillet, passer à Londres.** Lire la prévision déterministe à haute résolution, puis la dispersion des membres sur le graphique horaire. La hausse de température se retrouve dans les deux produits. Avant de révéler les observations, écrire quel maximum on annoncerait et à quelle heure on proposerait de réviser ce chiffre.
3. **Vérifier le 19 juillet.** Les maxima quotidiens atteignent 40,2 °C à Heathrow et St James’s Park. La médiane prévue se situe autour de 35 °C, proche du déterministe. Aucun membre du cycle étudié ne s’approche du maximum observé ce jour-là aux trois stations de la figure. Pour le briefing feu, la chaleur régionale constitue un signal anticipé. Humidité, rafales et heure d’une bascule près de la lisière restent à documenter séparément. [Analyse de la prévision par l’ECMWF](https://www.ecmwf.int/en/newsletter/173/news/predicting-heat-over-western-europe-summer-2022)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#axes) · [Vazzio](sondage-vazzio.md) · [Favone](sondage-favone.md).
