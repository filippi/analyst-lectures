"""Retrouver la partie haute de la montée M20 à partir des trames SondeHub.
Entrée : archive publique https://history.sondehub.org/serial/310-2-01868.json.gz
Utilisation : python scripts/telemetrie_saumos.py chemin/310-2-01868.json.gz
La partie basse provient de la montée officielle, conservée séparément.
"""
import csv
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "assets/sondages"


def reduce(path):
    with gzip.open(path, "rt") as stream:
        packets = json.load(stream)
    frames = defaultdict(list)
    for r in packets:
        if (
            r.get("serial") != "310-2-01868"
            or r["datetime"][:19] > "2026-07-25T13:19:27"
        ):
            continue
        if any(
            r.get(k) is None for k in ("pressure", "alt", "temp", "heading", "vel_h")
        ):
            continue
        ang = np.radians(r["heading"])
        rh = r.get("humidity")
        frames[r["frame"]].append(
            [
                r["pressure"],
                r["alt"],
                r["temp"],
                rh if rh is not None and 0 < rh <= 100 else np.nan,
                r["vel_h"] * np.sin(ang),
                r["vel_h"] * np.cos(ang),
            ]
        )
    bins = defaultdict(list)
    for vals in frames.values():
        vals = np.array(vals)
        row = np.median(vals, axis=0)
        hum = vals[np.isfinite(vals[:, 3]), 3]
        row[3] = np.median(hum) if len(hum) else np.nan
        if 170 < row[0] < 723.7 and row[1] > 2822:
            bins[int(row[0] // 10)].append(row)
    with (OUT / "saumos-telemetrie.csv").open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(
            ["p_hPa", "z_GPS_m", "T_C", "HR_pct", "u_ms", "v_ms", "trames", "trames_HR"]
        )
        for layer in sorted(bins, reverse=True):
            vals = np.array(bins[layer])
            row = np.median(vals, axis=0)
            hum = vals[np.isfinite(vals[:, 3]), 3]
            row[3] = np.median(hum) if len(hum) else np.nan
            writer.writerow(
                [round(x, 4) if np.isfinite(x) else "" for x in row]
                + [len(vals), len(hum)]
            )


if __name__ == "__main__":
    reduce(sys.argv[1])
