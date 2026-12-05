"""Extraire les petites fenêtres du film depuis les BUFR et les tables du rejeu."""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import subprocess

import numpy as np
from pyproj import CRS, Geod, Transformer

OUT = Path(__file__).resolve().parents[2] / "assets/radar"
CENTER = (-0.90, 44.70)
R = 6371000 * 4 / 3


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_table(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_table(name, rows):
    with (OUT / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def decode(reader, tables, path, moment):
    data = io.BytesIO(subprocess.check_output([reader, tables, path, moment]))
    header = tuple(map(float, data.readline().split()))
    return header, np.frombuffer(data.read(), np.float32).reshape(
        int(header[-2]), int(header[-1])
    )


def run(archive, retex, reader, tables):
    axis = np.arange(-12, 12.01, 0.25)
    x, y = np.meshgrid(axis * 1000, axis * 1000)
    crs = CRS.from_proj4("+proj=aeqd +lat_0=44.70 +lon_0=-0.90 +datum=WGS84 +units=m")
    lon, lat = Transformer.from_crs(crs, 4326, always_xy=True).transform(x, y)
    geod = Geod(ellps="WGS84")
    arrays = {"axis_km": axis}
    metadata = []
    jobs = []
    for end in ("1630", "1700", "1755"):
        for code in "ECB":
            jobs.append(("BORD", end, code, "PAM", "z"))
    jobs.extend(
        [("BORD", "1700", "C", "PAM", "rho"), ("BORD", "1700", "C", "PAG", "v")]
    )
    for end in ("1710", "1725"):
        jobs.append(("MOMU", end, "B", "PAM", "z"))
    for site, end, code, product, moment in jobs:
        folder = archive / f"{site}_{product}_072026" / "20260725"
        (path,) = folder.glob(f"{product}{code}*25{end}.gz")
        header, values = decode(reader, tables, path, moment)
        epoch, rlat, rlon, altitude, angle, da, r0, dr, na, nr = header
        az, _, dist = geod.inv(
            np.full_like(lon, rlon), np.full_like(lat, rlat), lon, lat
        )
        arc = dist / R
        slant = R * np.sin(arc) / np.cos(np.deg2rad(angle) + arc)
        ray = np.rint((az % 360) / da).astype(int) % int(na)
        gate = np.floor((slant - r0) / dr).astype(int)
        assert np.all((gate >= 0) & (gate < nr))
        key = f"{site}_{end}_{code}_{moment}"
        arrays[key] = values[ray, gate]
        metadata.append(
            dict(
                key=key,
                acquisition_utc=datetime.fromtimestamp(epoch, timezone.utc).isoformat(),
                elevation_deg=angle,
                range_step_m=dr,
                azimuth_step_deg=da,
                radar_lon=rlon,
                radar_lat=rlat,
                radar_alt_m=altitude,
                file=str(path.relative_to(archive)),
                sha256=digest(path),
            )
        )
    np.savez_compressed(OUT / "secteur.npz", **arrays)
    write_table("tours.csv", metadata)
    sources = {}
    for filename, output in [
        ("hauteurs_echo.csv", "sommets.csv"),
        ("controle_portes_natives.csv", "portes_hautes.csv"),
    ]:
        table = retex / filename
        sources[filename] = digest(table)
        rows = read_table(table)
        if filename.startswith("hauteurs"):
            rows = [r for r in rows if r["rayon_km"] == "12"]
        else:
            rows = [
                r
                for r in rows
                if r["radar"] == "MOMU"
                and r["elevation_deg"] == "4.6"
                and r["volume_utc"] in ("1710", "1725")
            ]
        for row in rows:
            if row["source"]:
                row["source"] = "/".join(Path(row["source"]).parts[-3:])
        write_table(output, rows)
    sweeps = read_table(retex / "balayages.csv")
    for row in sweeps:
        row["source"] = "/".join(Path(row["source"]).parts[-3:])
    write_table("volumes.csv", sweeps)
    manifest = {
        "origine": "Météo-France, réseau ARAMIS",
        "catalogue": "https://radarsmf.aeris-data.fr/",
        "centre_lon_lat": CENTER,
        "projection": crs.to_string(),
        "grille": "km, axe croissant est et nord",
        "tables_retex_sha256": sources,
    }
    (OUT / "provenance.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "retex", "reader", "tables"):
        parser.add_argument(name, type=Path)
    run(**vars(parser.parse_args()))
