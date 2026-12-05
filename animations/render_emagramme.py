"""Construit le film silencieux, ses chapitres MP4/WebVTT et le texte du formateur."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SCENE = ROOT / "animations/emagramme"
OUT = ROOT / "assets/emagramme"


def stamp(seconds):
    ms = round(1000 * seconds)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}.{ms%1000:03}"


OUTPUTS = (
    "lecture.mp4",
    "apercu.jpg",
    "chapitres.vtt",
    "commentaire-fr.vtt",
    "notes-fr.txt",
)
MANIFEST = OUT / "rendu.json"


def fingerprint(paths):
    result = {}
    for path in sorted(paths):
        if not path.is_file():
            return {}
        result[path.relative_to(ROOT).as_posix()] = hashlib.sha256(
            path.read_bytes()
        ).hexdigest()
    return result


def inputs():
    return fingerprint(
        [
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
    )


def sync_lesson(timeline):
    """Mettre à jour uniquement les minutages du Markdown écrit par le formateur."""
    path = ROOT / "FR/lire-emagramme.md"
    starts = {key: round(start) for key, start, _ in timeline}

    def timed_link(match):
        start = starts[match[2]]
        return f'{match[1]}{start}">{start//60:02}:{start%60:02}</a>'

    text = re.sub(
        r'(<a id="[^"]+" data-sequence="([^"]+)" href="\.\./assets/emagramme/lecture\.mp4#t=)\d+">\d+:\d+</a>',
        timed_link,
        path.read_text(),
    )
    duration = round(timeline[-1][2])
    text = re.sub(
        r"Ce film de \*\*\d+ min \d+ s\*\*",
        f"Ce film de **{duration//60} min {duration%60:02} s**",
        text,
    )
    path.write_text(text)


def run(if_needed=False):
    source_hashes = inputs()
    products = [OUT / name for name in OUTPUTS]
    if if_needed and source_hashes and MANIFEST.is_file():
        last = json.loads(MANIFEST.read_text())
        if last["sources"] == source_hashes and last["produits"] == fingerprint(
            products
        ):
            sync_lesson(last["chronologie"])
            print("Film vérifié par SHA-256, chapitres synchronisés.")
            return
    segments = json.loads((SCENE / "fr.json").read_text())["segments"]
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        cfg = work / "manim.cfg"
        cfg.write_text(
            "[CLI]\nbackground_color = #FFFFFF\nframe_width = 16\nframe_height = 9\n"
            "pixel_width = 1920\npixel_height = 1080\nframe_rate = 15\nverbosity = WARNING\n"
        )
        env = dict(
            os.environ,
            PYTHONPATH=str(SCENE.parent)
            + os.pathsep
            + os.environ.get("PYTHONPATH", ""),
            EMAGRAMME_TIMING=str(work / "timing.json"),
        )
        subprocess.run(
            [
                sys.executable,
                "-m",
                "manim",
                "--config_file",
                str(cfg),
                "--media_dir",
                str(work / "media"),
                "--disable_caching",
                "-o",
                "emagramme",
                str(SCENE / "film.py"),
                "Lesson01",
            ],
            cwd=work,
            env=env,
            check=True,
        )
        (movie,) = (work / "media").rglob("emagramme.mp4")
        timeline = json.loads((work / "timing.json").read_text())
        meta, chapters, subtitles, notes = (
            [";FFMETADATA1"],
            ["WEBVTT", ""],
            ["WEBVTT", ""],
            [],
        )
        for seg, (ident, start, end) in zip(segments, timeline, strict=True):
            if ident != seg["id"]:
                raise ValueError(f"Chronologie incohérente : {ident}")
            title = seg["chapter"].split(" / ", 1)[-1].capitalize()
            meta.extend(
                [
                    "[CHAPTER]",
                    "TIMEBASE=1/1000",
                    f"START={round(start*1000)}",
                    f"END={round(end*1000)}",
                    "title=" + title,
                ]
            )
            chapters.extend([f"{stamp(start)} --> {stamp(end)}", title, ""])
            notes.extend([f"{stamp(start)[:8]}   {title}", seg["notes"], ""])
            sentences = re.split(r"(?<=[.!?])\s+", seg["notes"])
            total = sum(len(s) for s in sentences)
            cursor = start
            for sentence in sentences:
                next_time = cursor + (end - start) * len(sentence) / total
                subtitles.extend(
                    [f"{stamp(cursor)} --> {stamp(next_time)}", sentence, ""]
                )
                cursor = next_time
        (work / "meta.txt").write_text("\n".join(meta) + "\n")
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-i",
                str(movie),
                "-f",
                "ffmetadata",
                "-i",
                str(work / "meta.txt"),
                "-map",
                "0:v:0",
                "-map_chapters",
                "1",
                "-c:v",
                "copy",
                "-an",
                "-movflags",
                "+faststart",
                str(OUT / "lecture.mp4"),
            ],
            check=True,
        )
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-ss",
                "85",
                "-i",
                str(OUT / "lecture.mp4"),
                "-frames:v",
                "1",
                "-update",
                "1",
                str(OUT / "apercu.jpg"),
            ],
            check=True,
        )
        probe = json.loads(
            subprocess.check_output(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-show_streams",
                    "-show_chapters",
                    "-show_format",
                    "-of",
                    "json",
                    str(OUT / "lecture.mp4"),
                ]
            )
        )
        if (
            len(probe["chapters"]) != len(segments)
            or any(stream["codec_type"] == "audio" for stream in probe["streams"])
            or abs(float(probe["format"]["duration"]) - timeline[-1][2]) > 0.15
        ):
            raise ValueError("Durée, chapitrage ou pistes du film incohérents.")
        sync_lesson(timeline)
        for name, lines in (
            ("chapitres.vtt", chapters),
            ("commentaire-fr.vtt", subtitles),
            ("notes-fr.txt", notes),
        ):
            (OUT / name).write_text("\n".join(lines).rstrip() + "\n")

    MANIFEST.write_text(
        json.dumps(
            {
                "sources": source_hashes,
                "produits": fingerprint(products),
                "chronologie": timeline,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--if-needed",
        action="store_true",
        help="Réutiliser le film si les sources et les produits ont les mêmes empreintes.",
    )
    run(parser.parse_args().if_needed)
