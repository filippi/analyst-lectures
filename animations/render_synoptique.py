"""Rendre le film sur les situations synoptiques et ses planches de cours."""
import argparse
from pathlib import Path
from film_chapitres import ROOT, render
from synoptique.parcours import BRIEFS, OUT, chapters
from synoptique.planches import save_figures
from synoptique.tableaux import update

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--if-needed", action="store_true")
    update()
    scene = ROOT / "animations/synoptique"
    files = [scene / s for s in ("parcours.py", "planches.py", "film.py")]
    files += [
        OUT / s
        for s in (
            "climat.csv",
            "station.csv",
            "arome.csv",
            "cartes_gefs.npz",
            "analyses.npz",
            "fond.json",
            "membres.csv",
        )
    ]
    files += [
        ROOT / "assets/pictos" / (k + ".svg")
        for k in sorted({k for b in BRIEFS for k in b.icons})
    ]
    seg = [dict(id=c.id, chapter=c.title, notes=c.notes) for c in chapters()]
    render(
        "synoptique",
        "lire-situation-synoptique.md",
        "LireSituation",
        "SYNOPTIQUE_TIMING",
        [
            *files,
            ROOT / "assets/radar/sommets.csv",
            ROOT / "animations/requirements.txt",
            Path(__file__).resolve(),
        ],
        parser.parse_args().if_needed,
        segments=seg,
        illustrated=(
            ("situation-17h.png", "trajectoires.png", "ensemble.png", "blocage.png"),
            save_figures,
        ),
    )
