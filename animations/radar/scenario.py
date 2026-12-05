"""Chaque étape associe un geste de lecture à une conclusion visible à l'écran."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Chapter:
    id: str
    title: str
    visual: str
    source: str
    steps: tuple
    notes: str


CHAPTERS = (
    Chapter(
        "balayage",
        "Que mesure un tour d’antenne ?",
        "balayage",
        "Schéma en plan · angle d’élévation fixé",
        (
            (
                "Suivre l’impulsion sur un rayon.",
                "Le délai entre émission et retour situe la cible en distance.",
            ),
            (
                "Faire tourner l’antenne au même angle.",
                "Chaque azimut ajoute une rangée de portes au balayage.",
            ),
            (
                "Changer d’élévation, puis recommencer.",
                "Un volume assemble ces tours successifs. Chaque tour garde sa propre heure.",
            ),
        ),
        "Faire dessiner un rayon, une porte et un tour. Le faisceau a une largeur et la mesure porte sur des particules dans un volume. La portée est oblique. La datation d’un volume renvoie ici à sa fin nominale.",
    ),
    Chapter(
        "geometrie",
        "À quelle altitude passe le faisceau ?",
        "géométrie",
        "Coupe calculée · Mérignac vers 44,70° N, 0,90° O · réfraction standard",
        (
            (
                "Partir de l’antenne de Mérignac.",
                "À 0,8°, le faisceau traverse le secteur à quelques centaines de mètres d’altitude.",
            ),
            (
                "Garder la même distance, pointer à 3°.",
                "Au-dessus du point suivi, le centre du faisceau passe maintenant à environ 1,23 km.",
            ),
            (
                "Ajouter le tour à 6°.",
                "Une couche peut se trouver entre deux faisceaux. Leur espacement augmente avec la distance.",
            ),
        ),
        "Lire à la verticale du trait pointillé. L’altitude est rapportée au niveau moyen de la mer (MSL). Les courbes indiquent les centres des faisceaux avec une Terre effective de rayon 4/3 du rayon terrestre. La réfraction réelle et la largeur du faisceau limitent la précision.",
    ),
    Chapter(
        "tours",
        "Comparer trois élévations du même volume",
        "tours",
        "Bordeaux · réflectivité PAM · volume de 19 h 00 à Paris (17 h 00 UTC)",
        (
            (
                "Repérer l’écho du tour bas.",
                "L’origine des axes marque le centre du secteur. Le nord est en haut sur toutes les cartes.",
            ),
            (
                "Retrouver le noyau sur le tour moyen.",
                "Le tour à 3° est antérieur de 2 min 07 s au tour à 0,8°.",
            ),
            (
                "Lire les trois heures avant d’interpréter l’inclinaison.",
                "Le tour le plus haut a été acquis le premier. Un noyau mobile peut changer de place entre deux tours.",
            ),
        ),
        "Les axes sont des kilomètres autour de 44,70° N et 0,90° O. Le gris regroupe les portes sous le seuil d’affichage ou sans valeur exploitable. Suivre la forme de l’écho et sa continuité. Les cartes à 0,8°, 3° et 6° proviennent respectivement de 18 h 58 min 39 s, 18 h 56 min 32 s et 18 h 55 min 48 s à Paris.",
    ),
    Chapter(
        "reflectivite",
        "Lire la réflectivité à seuil annoncé",
        "intensité",
        "Bordeaux · 3° · 18 h 56 min 32 s à Paris · même acquisition à chaque étape",
        (
            (
                "Afficher les échos à partir de 5 dBZ.",
                "Les retours les plus faibles dessinent une enveloppe étendue.",
            ),
            (
                "Relever le seuil d’affichage à 20 dBZ.",
                "Une hausse de 10 dBZ correspond à un facteur dix du facteur de réflectivité linéaire.",
            ),
            (
                "Isoler les portes à 40 dBZ et plus.",
                "Le point A atteint 47 dBZ. Débris et hydrométéores peuvent tous deux contribuer au retour.",
            ),
        ),
        "Exercice : lever le seuil et décrire ce qui subsiste près du repère A. Les trois vues sont tirées du même tour. La taille, la nature et la concentration des cibles influencent le signal. Une relation réflectivité–pluie calibrée sur des gouttes serait ambiguë dans le panache.",
    ),
    Chapter(
        "doppler",
        "Lire le signe et la projection Doppler",
        "projection",
        "Schéma · déplacement de 8 m/s dans le plan du faisceau · convention du produit PAG",
        (
            (
                "Faire avancer la cible vers l’antenne.",
                "Dans le PAG de Météo-France, le rapprochement porte un signe positif.",
            ),
            (
                "Inverser le mouvement.",
                "Un éloignement à 8 m/s donne ici une composante radiale de −8 m/s.",
            ),
            (
                "Faire traverser le rayon à la même vitesse.",
                "La distance varie très peu à cet instant. Une vitesse radiale proche de zéro reste compatible avec un mouvement rapide.",
            ),
        ),
        "La vitesse provient du déphasage des retours successifs. Une seule visée donne une projection du mouvement des diffuseurs. Avant de conclure à une rotation, étudier la géométrie des signes, leur continuité et la possibilité d’un repliement de vitesse. Vérifier la convention du produit ouvert.",
    ),
    Chapter(
        "point",
        "Retrouver la même cible dans trois produits",
        "moments",
        "Bordeaux · même tour à 3° · repère A à 44,70° N, 0,90° O",
        (
            (
                "Localiser A dans le noyau réflectif.",
                "Le cercle est centré sur une porte PAM à 47 dBZ.",
            ),
            (
                "Lire la porte de vitesse qui couvre A.",
                "−2,7 m/s dans le PAG : les diffuseurs s’éloignent de Mérignac le long du faisceau.",
            ),
            (
                "Comparer les empreintes des mesures.",
                "À A, ρHV vaut 0,83. Z et ρHV partagent une porte PAM ; la porte Doppler PAG est plus large.",
            ),
        ),
        "La carte met les deux produits dans le même repère par plus proche porte. Z et ρHV ont ici un pas de 240 m en portée et 0,5° en azimut. La vitesse a un pas de 1 km et 1°. Le sens radial seul laisse indéterminées la composante transverse et la vitesse du vent à la lisière.",
    ),
    Chapter(
        "correlation",
        "Que suggère un ρHV abaissé ?",
        "polar",
        "Bordeaux · PAM · ρHV affiché sur les portes où Z ≥ 10 dBZ",
        (
            (
                "Repérer le noyau en réflectivité.",
                "La double polarisation compare les signaux rétrodiffusés horizontalement et verticalement.",
            ),
            (
                "Examiner la cohérence des deux signaux.",
                "Des particules diverses peuvent abaisser ρHV. Un signal proche du bruit peut produire le même effet.",
            ),
            (
                "Comparer le cœur et les bords.",
                "Des débris sont plausibles dans une colonne reliée au feu. Chercher aussi des hydrométéores et vérifier le signal satellite.",
            ),
        ),
        "Un coefficient proche de un traduit des signaux polarisés très corrélés. Une baisse peut venir d’un mélange de cibles, de débris, d’effets de propagation ou du bruit. Le décodeur place les codes les plus faibles au plancher 0,31. Considérer le seuil de Z, la continuité avec la source et les observations indépendantes.",
    ),
    Chapter(
        "volumes",
        "Suivre un angle fixe dans le temps",
        "temps",
        "Bordeaux · PAM à 3° · même emprise, même seuil de 5 dBZ",
        (
            (
                "Commencer à 18 h 26.",
                "Fixer l’élévation et les axes permet de suivre le changement d’emprise.",
            ),
            (
                "Comparer le tour suivant montré à 18 h 56.",
                "La partie la plus réfléchissante devient plus étendue près du centre.",
            ),
            (
                "Rechercher le noyau à 19 h 51.",
                "L’écho a évolué et se décale. Son déplacement inclut le transport des particules en altitude.",
            ),
        ),
        "Les trois images sont espacées d’environ trente puis cinquante-cinq minutes. Ce sont des instantanés sélectionnés. Pour suivre un noyau entre ces vues, reprendre les volumes intermédiaires. Pour mesurer la progression du front au sol, utiliser les contours horodatés du feu.",
    ),
    Chapter(
        "momuy",
        "Quand l’écho devient-il convaincant en altitude ?",
        "haut",
        "Momuy · tour à 4,6° · cercle de contrôle de 12 km · PAM, seuil de 5 dBZ",
        (
            (
                "Chercher l’écho faible à 19 h 05 min 56 s.",
                "Dans le disque, quatre portes natives atteignent 5 dBZ ; aucune n’atteint 10 dBZ.",
            ),
            (
                "Reprendre le même angle à 19 h 20 min 55 s.",
                "394 portes atteignent 5 dBZ, dont 270 à 10 dBZ ou davantage. Le maximum atteint 31 dBZ.",
            ),
            (
                "Comparer le signal haut à quinze minutes d’intervalle.",
                "L’étendue et la persistance verticale doivent être contrôlées avant d’annoncer un sommet.",
            ),
        ),
        "Les deux vues gardent la même palette. Les décomptes viennent des portes polaires PAM avant projection, dans le disque. Au premier tour, le signal ténu peut disparaître sur la grille d’affichage. Les nombres de portes servent ici à comparer deux tours d’un seul produit.",
    ),
    Chapter(
        "sommet",
        "Suivre le plus haut écho retenu",
        "série",
        "Bordeaux et Momuy · 40 volumes PAG · disque de 12 km · seuils fixes",
        (
            (
                "À 18 h 45, lire les deux seuils.",
                "Les plus hauts centres retenus atteignent 6,75 km à 5 et à 10 dBZ.",
            ),
            (
                "Avancer jusqu’à 19 h 25.",
                "Les centres atteignent 11,02 km à 5 dBZ et 10,93 km à 10 dBZ.",
            ),
            (
                "Suivre ensuite la baisse des hauteurs détectées.",
                "Une dent peut venir des angles disponibles. La pente de la courbe ne mesure pas la vitesse d’ascendance.",
            ),
        ),
        "On recherche sur chaque radar au moins trois portes contiguës sur deux rayons, puis une même case atteignant le seuil sur deux élévations consécutives du radar. Le maximum sectoriel est pris sur les deux radars. Un seuil plus élevé privilégie les échos plus réfléchissants. Les volumes réunissent des acquisitions successives.",
    ),
    Chapter(
        "encadrer",
        "Encadrer le sommet à 10 dBZ",
        "encadrement",
        "Momuy · volume de 20 h 40 à Paris · une même case · altitudes MSL",
        (
            (
                "Lire le dernier centre au-dessus du seuil.",
                "À 4,39 km, cette porte donne 13 dBZ.",
            ),
            (
                "Chercher le tour immédiatement supérieur.",
                "À 6,51 km, le retour vaut 0 dBZ. Le seuil de 10 dBZ se trouve entre les deux centres si le profil est continu.",
            ),
            (
                "Interpoler localement entre les deux mesures.",
                "L’estimation vaut 4,88 km. L’altitude du sommet nuageux demande une autre observation.",
            ),
        ),
        "Une interpolation linéaire en dBZ est admise ici si l’écart vertical ne dépasse pas 3 km et si le tour supérieur, valide, donne une valeur comprise entre zéro et le seuil exclu. Sans encadrement adéquat, transmettre le centre mesuré avec son heure, son seuil et son secteur. Comparer avec le satellite, la foudre et les observations au sol pour qualifier la convection profonde.",
    ),
)
