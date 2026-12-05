"""Rendre le film de lecture de l’émagramme."""
import argparse
from pathlib import Path
from film_chapitres import ROOT, render

SCENE = ROOT / "animations/emagramme"
OUT = ROOT / "assets/emagramme"


def inputs():
    return [
        *SCENE.rglob("*.py"),
        SCENE / "fr.json",
        Path(__file__).resolve(),
        ROOT / "animations/requirements.txt",
        OUT / "lesson01_synthetic.csv",
        OUT / "lesson01_synthetic.json",
        ROOT / "assets/saumos/merignac-20260724.csv",
        ROOT / "assets/saumos/aqua-20260724.jpg",
        ROOT / "assets/sondages/diagrammes/74626-201306301200.png",
    ]


def run(if_needed=False):
    render(
        "emagramme",
        "lire-emagramme.md",
        "Lesson01",
        "EMAGRAMME_TIMING",
        inputs(),
        if_needed,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--if-needed",
        action="store_true",
        help="Réutiliser le film si les sources et les produits ont les mêmes empreintes.",
    )
    run(parser.parse_args().if_needed)
