"""Régénère les vidéos pédagogiques et leurs figures fixes."""
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "figures"


def render(name, scene):
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        subprocess.run([sys.executable, "-m", "manim", "-qm", "--frame_rate", "24",
                        "--media_dir", work, "--disable_caching", "--output_file", name,
                        str(ROOT / "animations" / (name + ".py")), scene], check=True)
        movie, = Path(work).rglob(name + ".mp4")
        # Normalise les fichiers pour la lecture HTML5 et extrait l’état final.
        video = Path(work) / "web.mp4"
        poster = Path(work) / "poster.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(movie), "-an",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        str(video)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.15", "-i",
                        str(video), "-frames:v", "1", str(poster)], check=True)
        (OUT / (name + ".mp4")).write_bytes(video.read_bytes())
        (OUT / (name + ".png")).write_bytes(poster.read_bytes())


if __name__ == "__main__":
    render("bascule", "Bascule")
    render("panache_pyrocu", "PanachePyroCu")
