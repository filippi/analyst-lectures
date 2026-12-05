"""Générer le parcours radar, les pistes écrites et les chapitres."""
import argparse
from pathlib import Path
from film_chapitres import ROOT, render
from radar.scenario import CHAPTERS
from radar.planches import save_figures

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--if-needed", action="store_true")
    scene = ROOT / "animations/radar"
    assets = ROOT / "assets/radar"
    segments = [{"id": c.id, "chapter": c.title, "notes": c.notes} for c in CHAPTERS]
    sources = [scene / name for name in ("planches.py", "film.py", "scenario.py")]
    sources += [
        assets / name
        for name in ("secteur.npz", "tours.csv", "sommets.csv", "portes_hautes.csv")
    ]
    render(
        "radar",
        "lire-radar.md",
        "LectureRadar",
        "RADAR_TIMING",
        [*sources, Path(__file__).resolve(), ROOT / "animations/requirements.txt"],
        parser.parse_args().if_needed,
        segments=segments,
        illustrated=(("trois-moments.png", "chronogramme.png"), save_figures),
    )
