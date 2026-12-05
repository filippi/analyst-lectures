"""Regenerate the shared, text-free figure and video from one Manim scene."""
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "figures"


def render():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        subprocess.run([sys.executable, "-m", "manim", "-qm", "--frame_rate", "24",
                        "--media_dir", work, "--disable_caching", "--output_file", "bascule",
                        str(ROOT / "animations/bascule.py"), "Bascule"], check=True)
        movie, = Path(work).rglob("bascule.mp4")
        # Normalise les fichiers pour la lecture HTML5 et extrait l’état final.
        video = Path(work) / "web.mp4"
        poster = Path(work) / "poster.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(movie), "-an",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        str(video)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.15", "-i",
                        str(video), "-frames:v", "1", str(poster)], check=True)
        (OUT / "bascule.mp4").write_bytes(video.read_bytes())
        (OUT / "bascule.png").write_bytes(poster.read_bytes())


if __name__ == "__main__":
    render()
