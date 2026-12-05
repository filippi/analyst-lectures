"""Questions de prévision, pictogrammes prioritaires et hypothèses du catalogue."""
from dataclasses import dataclass
from pathlib import Path
import csv
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets/synoptique"


def rows(name):
    with (OUT / name).open() as stream:
        return list(csv.DictReader(stream))


def fr(value, dec=1):
    return f"{float(value):.{dec}f}".replace(".", ",")


def ensemble(hour):
    members = [r for r in rows("membres.csv") if int(r["heure_Paris"]) == hour]
    assert len({r["membre"] for r in members}) == 31
    wet = [float(r["pluie_3h_mm"]) for r in members if r["pluie_3h_mm"] != ""]
    return (
        sum(float(r["cape_J_kg"]) >= 500 for r in members),
        sum(v >= 1 for v in wet),
        len(wet),
        sum(float(r["low_hpa"]) < 985 for r in members),
    )


def shift(row):
    return (
        min(float(row["vent_ms"]), float(row["vent_3h_avant_ms"])) >= 3
        and abs(float(row["rotation_deg"])) >= 45
    )


def wind_votes(hour):
    return sum(shift(r) for r in rows("membres.csv") if int(r["heure_Paris"]) == hour)


def forecast(hour, site="Saumos"):
    return next(
        r
        for r in rows("arome.csv")
        if int(r["bulletin_Paris"]) == hour and r["site"] == site
    )


@dataclass(frozen=True)
class Brief:
    hour: int
    question: str
    icons: tuple
    labels: tuple
    rationale: str
    test: str


BRIEFS = (
    Brief(
        0,
        "Quel régime succède à la dorsale ?",
        ("depression", "inversion", "panache"),
        ("Perturbation", "Couche nocturne", "Panache sec"),
        "Le flux d’ouest persiste dans la prévision de surface. Une couche nocturne stable pourrait isoler le feu du vent d’altitude.",
        "Comparer le vent de surface au profil vertical. Une inversion s’identifie sur la température mesurée en altitude.",
    ),
    Brief(
        3,
        "L’instabilité peut-elle être libérée de nuit ?",
        ("depression", "pyrocu", "pluie"),
        ("Perturbation", "Condensation", "Averses"),
        "L’humidité de surface et la CAPE diagnostiquée dans les 180 premiers hPa ouvrent un scénario de condensation si une ascendance atteint la saturation.",
        "Relever la CIN et l’altitude de la couche humide au sondage. Guetter un nuage qui se forme dans le prolongement de la fumée.",
    ),
    Brief(
        6,
        "Que peut changer le mélange matinal ?",
        ("inversion", "thermiques", "rafale"),
        ("Rupture d’inversion", "Thermiques", "Rafales"),
        "Après le lever du soleil, le chauffage du sol peut épaissir la couche mélangée et rabattre du vent si le profil en contient davantage en altitude.",
        "Suivre la hausse de température, le creusement de la couche mélangée et l’apparition de bouffées de vent en station.",
    ),
    Brief(
        9,
        "Où pourrait se former une convergence ?",
        ("brises", "panache", "pyrocu"),
        ("Front de brise", "Panache sec", "PyroCu"),
        "Un vent d’ouest sur la côte peut pénétrer vers l’intérieur. Une rencontre de flux, si elle existe, peut aider le panache à se soulever.",
        "Comparer les directions du Porge, de Saumos et de Mérignac. Chercher une ligne mobile au radar ou dans les cumulus.",
    ),
    Brief(
        12,
        "Air sec au sol, nuage possible en altitude ?",
        ("rafale", "brandon", "pyrocu"),
        ("Rafales", "Brandons", "PyroCu"),
        "Un après-midi plus sec au sol favorise le mélange. L’environnement peut encore soutenir de la convection si une parcelle franchit son inhibition.",
        "Comparer point de rosée mesuré et prévu. Vérifier la condensation sur la colonne et rechercher les foyers déportés au sol.",
    ),
    Brief(
        15,
        "Qu’est-ce qui pourrait faire basculer le scénario ?",
        ("brises", "fusion-colonnes", "pyrocb"),
        ("Convergence", "Fusion de colonnes", "PyroCb"),
        "Un vent prévu plus nord-ouest déplace le secteur sous le vent. Si des foyers actifs alimentent une même ascendance, examiner la branche profonde.",
        "Suivre les tours successifs. Une colonne continue qui gagne plusieurs étages, puis une électrisation colocalisée, renforcent le diagnostic.",
    ),
    Brief(
        18,
        "D’où viendrait une rafale en lisière ?",
        ("densite", "outflow", "foudre"),
        ("Sortie d’orage", "Sortie du pyroCb", "Foudre"),
        "Une cellule extérieure et une colonne issue du feu peuvent toutes deux produire un courant sortant. Garder les deux origines ouvertes.",
        "Remonter le front de rafales jusqu’à sa cellule. Croiser heures radar, direction du vent, refroidissement et réseau de foudre.",
    ),
    Brief(
        21,
        "Le retour de l’humidité atteint-il tout le feu ?",
        ("pluie", "rafale", "panache"),
        ("Pluie au sol", "Rafales", "Reprises"),
        "Le refroidissement et la hausse de l’humidité peuvent modérer l’activité. Les rafales et les zones restées sèches autorisent encore des reprises.",
        "Comparer les cumuls de plusieurs pluviomètres aux contours actifs et aux points chauds. Mesurer de nouveau le vent après l’averse.",
    ),
)

# Heures où une branche secondaire mérite un contrôle ; la priorité est portée par BRIEFS.
CONDITIONS = {
    "depression": (
        "Lire le creux de pression et l’évolution de la masse d’air sur plusieurs cartes.",
        range(0, 24, 3),
    ),
    "blocage": (
        "Contexte antérieur sur l’Atlantique. Suivre la persistance du gradient de Z500 et sa position.",
        (),
    ),
    "front": (
        "Vérifier le contraste de masse d’air et sa cohérence spatiale autour de la bascule.",
        (6, 9, 12, 15, 18, 21),
    ),
    "rafale": (
        "Comparer le profil de vent, le mélange et les rafales de station.",
        (0, 3, 9, 15, 18),
    ),
    "jet": (
        "Chercher un maximum de vent dans le profil avant d’évoquer un jet ou son rabattement.",
        (0, 3, 6),
    ),
    "thermiques": (
        "Chercher une couche mélangée croissante et des alignements de cumulus.",
        (9, 12, 15),
    ),
    "inversion": (
        "Mesurer la stabilité près du sol et son évolution après le lever ou le coucher du soleil.",
        (3, 9, 21),
    ),
    "brises": (
        "Établir la pénétration du flux maritime par un transect côte–intérieur et les lignes de convergence.",
        (6, 12, 18),
    ),
    "col": (
        "Le secteur suivi est une plaine littorale sans col canalisant le flux à cette échelle.",
        (),
    ),
    "foehn": (
        "Le secteur suivi se trouve à distance d’un versant sous le vent susceptible de porter un foehn local.",
        (),
    ),
    "ressaut": (
        "Il faudrait une barrière et une couche favorable au ressaut dans le secteur suivi.",
        (),
    ),
    "lateral": (
        "La propagation latérale sous une crête exige une crête et un versant exposé.",
        (),
    ),
    "ravin": (
        "La géométrie de ravin nécessaire au tirage accéléré est absente du secteur étudié.",
        (),
    ),
    "appel": (
        "Vérifier des vents convergeant vers le front depuis plusieurs positions.",
        (6, 9, 12, 15, 18),
    ),
    "pulsation": (
        "Une vidéo rapprochée du front peut documenter les bouffées de flamme.",
        (9, 12, 15, 18),
    ),
    "panache": (
        "Le feu actif peut former une colonne sèche ; tracer sa continuité avec la source.",
        (3, 6, 12, 15, 18),
    ),
    "pyrocu": (
        "Vérifier une base nuageuse attachée à la fumée et sa persistance.",
        (6, 15, 18),
    ),
    "pyrocb": (
        "Exiger continuité avec le feu, croissance profonde et indices satellitaires ou électriques concordants.",
        (3, 9, 12, 18),
    ),
    "fusion-colonnes": (
        "Deux sources thermiques puis une ascendance commune demandent des vues successives.",
        (9, 12, 18),
    ),
    "virga": (
        "Chercher des précipitations en altitude surmontant une sous-couche sèche.",
        (9, 12, 15, 18),
    ),
    "microburst": (
        "Chercher un noyau précipitant, puis une divergence localisée et une rafale au sol.",
        (12, 15, 18, 21),
    ),
    "densite": (
        "Dater une ligne de rafales et la relier à l’orage extérieur éventuellement à l’origine du signal.",
        (9, 12, 15, 21),
    ),
    "outflow": (
        "Relier la descente au noyau issu du feu et vérifier son arrivée au sol.",
        (12, 15, 21),
    ),
    "foudre": (
        "Associer les décharges à la cellule suivie dans le même secteur et la même fenêtre.",
        (3, 9, 12, 15, 21),
    ),
    "pluie": (
        "Une quantité mouillante dépend du cumul reçu sur le périmètre et de l’état du combustible.",
        (0, 6, 9, 12, 15, 18),
    ),
    "vortex": (
        "Une rotation organisée exige Doppler et imagerie concordante à plusieurs instants.",
        (12, 15, 18),
    ),
    "rouleaux": (
        "Des structures longitudinales répétées dans les flammes ou la fumée exigent une vue adaptée.",
        (9, 12, 15, 18),
    ),
    "brandon": (
        "Rechercher des particules transportées puis des foyers sous le vent du front.",
        (6, 9, 15, 18, 21),
    ),
    "sautes": (
        "Vérifier au sol des départs séparés dans l’axe du transport des brandons.",
        (9, 12, 15, 18, 21),
    ),
    "jonction": (
        "Comparer des contours datés pour établir le rapprochement de deux fronts actifs.",
        (9, 12, 15, 18),
    ),
    "ombrage": (
        "Comparer rayonnement et température sous la fumée et hors de son ombre.",
        (9, 12, 15, 18),
    ),
}


@dataclass(frozen=True)
class Chapter:
    id: str
    title: str
    text: tuple
    notes: str


def chapters():
    chapters = [
        Chapter(
            "climat",
            "Trente jours avant le feu",
            (
                "Lire la période du 22 juin au 21 juillet à Mérignac.",
                "Comparer la moyenne des maximales et le cumul de pluie aux mêmes dates de 1991–2020.",
            ),
            "La moyenne des maximales atteint 34,97 °C contre 26,65 °C. Le cumul de pluie est de 24,2 mm pour une référence de 49,45 mm. Ce contexte stationnel dure plusieurs semaines. L’échéance d’une bascule relève des cartes de prévision.",
        ),
        Chapter(
            "blocage",
            "Situer le blocage atlantique",
            (
                "Tracer les hauteurs à 500 hPa et repérer le renflement vers le nord.",
                "Rechercher une inversion du gradient sur plusieurs jours consécutifs.",
                "Comparer son emprise le 22 et le 24 juillet, avant le premier bulletin.",
            ),
            "Reconstruction ERA5T à 12 UTC. Les points teintés vérifient les deux critères de gradient indiqués dans la fiche. Une dorsale devient un candidat au blocage si l’inversion présente une emprise et une persistance. Du 18 au 22, 380 cases satisfont le test chaque jour. Le 24, le domaine ne compte plus que 31 cases détectées. Saumos reste à l’est du signal.",
        ),
        Chapter(
            "cartes",
            "Lire trois champs sur une carte prévue",
            (
                "Les lignes de Z500 situent les dorsales et les talwegs.",
                "Les isobares situent la dépression au sol et le gradient de pression.",
                "La température à 850 hPa permet de suivre le changement de masse d’air.",
            ),
            "Ces cartes proviennent du contrôle GEFS initialisé le 24 à 12 UTC. Approfondissement dépressionnaire au nord de l’Europe et refroidissement sur le Sud-Ouest français sont deux évolutions distinctes. Chercher les contrastes thermiques et la bascule en station avant de dater un passage frontal sur le feu.",
        ),
        Chapter(
            "arrivee",
            "Suivre le déplacement de la dépression",
            (
                "Situer la Gironde sur le flanc sud du système nord-européen.",
                "Avancer de trois heures en trois heures sur les cartes du même cycle.",
                "Comparer la baisse de T850 et l’évolution de la pression près du feu.",
            ),
            "Le contrôle GEFS place un minimum intérieur vers 3,5° O et 62,5° N à 05 h, puis 4° E et 64,5° N à 23 h de Paris. Les isobares et le contraste thermique évoluent à l’échelle de l’Europe. En Gironde, le contrôle prévoit une baisse de T850 accompagnée en fin de journée d’une hausse de pression.",
        ),
        Chapter(
            "ensemble",
            "Lire la dispersion entre membres",
            (
                "Suivre les positions des minima de pression pour un même cycle.",
                "Comparer la dispersion du centre et la pression minimale dans le secteur.",
                "Compter les membres séparément pour chaque critère météorologique.",
            ),
            "Les trajectoires relient les minima intérieurs successifs de chaque membre dans une fenêtre fixe. Une rupture ou une permutation des minima reste possible. Le seuil de 985 hPa porte sur le minimum du secteur entier. La CAPE et la pluie sont lues au point de grille girondin. La fréquence brute reflète un scénario de modèle et demande une calibration sur d’autres dates pour devenir une probabilité vérifiée.",
        ),
    ]
    for b in BRIEFS:
        r = forecast(b.hour)
        n, w, d, p = ensemble(b.hour + 2)
        chapters.append(
            Chapter(
                f"h{b.hour:02}",
                f"{b.hour:02} h · {b.question}",
                (
                    f"Prévision à {b.hour+2:02} h. Lire d’abord la carte européenne.",
                    b.rationale,
                    b.test,
                ),
                f"Bulletin pédagogique de {b.hour:02} h de Paris, valable à {b.hour+2:02} h. À Saumos, AROME prévoit {fr(r['temperature_2m'])} °C, {r['relative_humidity_2m']} % d’humidité et des rafales à {fr(r['wind_gusts_10m'])} km/h. Dans GEFS, {n} membres sur 31 franchissent ou atteignent 500 J/kg de CAPE et {w} sur {d} atteignent 1 mm en trois heures. {b.rationale} {b.test}",
            )
        )
    chapters.extend(
        [
            Chapter(
                "verifier",
                "Revenir aux observations du 25",
                (
                    "À Mérignac, confronter le vent, la température et l’humidité au point AROME voisin.",
                    "À 14 h, la station mesure 92 % d’humidité et la direction du vent vaut 160°.",
                    "En soirée, suivre les balayages de Momuy et les éclairs dans le secteur de la colonne.",
                ),
                "Vérification après les huit bulletins. À 14 h, AROME prévoyait 44 % d’humidité au point de Mérignac. La station mesure 92 % et 1,4 mm dans l’heure. Les centres radar à 10 dBZ atteignent 6,75 km à 18 h 45 et 10,93 km à 19 h 25. La première détection électrique dans le disque étudié depuis 16 h locales date de 19 h 01 min 26 s. Ces observations apportent une information que la fréquence de CAPE seule ne peut donner.",
            ),
            Chapter(
                "transmettre",
                "Que transmettre pour les trois prochaines heures ?",
                (
                    "Nommer le mécanisme possible, le secteur et la fenêtre horaire.",
                    "Donner le cycle, le critère et le nombre de membres disponibles.",
                    "Annoncer le signal qui conduirait à réviser le scénario.",
                ),
                "Distinguer ce que le système de prévision estime à l’échelle de sa maille, ce qui dépend du feu et ce qui a été observé. La revue des 31 entrées du catalogue accompagne la frise. Reprendre le bulletin de 15 h, masquer la vérification, puis expliquer quelle nouvelle observation justifierait de passer du pyroCu possible à la convection profonde documentée.",
            ),
        ]
    )
    return chapters
