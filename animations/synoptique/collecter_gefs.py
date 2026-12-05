"""Extraire le cycle GEFS du 24/07 à 12 UTC par index et requêtes HTTP partielles."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
from urllib.request import Request, urlopen
from time import sleep

import numpy as np

OUT = Path(__file__).resolve().parents[2] / "assets/synoptique"
ROOT = "https://noaa-gefs-pds.s3.amazonaws.com/gefs.20260724/12/atmos/pgrb2ap5/"
FIELDS = {
    "u10": ("UGRD", "10 m above ground"),
    "v10": ("VGRD", "10 m above ground"),
    "cape": ("CAPE", "180-0 mb above ground"),
    "rain": ("APCP", "surface"),
    "z500": ("HGT", "500 mb"),
    "t850": ("TMP", "850 mb"),
    "mslp": ("PRMSL", "mean sea level"),
}
CUTOFF = "2026-07-24T22:00:00+00:00"  # Premier bulletin du 25 à 00 h de Paris.


def get(url, start=None, end=None):
    headers = (
        {}
        if start is None
        else {"Range": f"bytes={start}-{end if end is not None else ''}"}
    )
    for attempt in range(4):
        try:
            with urlopen(Request(url, headers=headers), timeout=45) as res:
                if start is not None and (
                    res.status != 206
                    or not res.headers.get("Content-Range", "").startswith(
                        f"bytes {start}-"
                    )
                ):
                    raise ValueError(f"Plage non respectée : {url}")
                body = res.read(2500000)
                if (
                    start is not None
                    and end is not None
                    and len(body) != end - start + 1
                ):
                    raise ValueError("Taille de la plage incorrecte")
                return (
                    body,
                    parsedate_to_datetime(res.headers["Last-Modified"]).isoformat(),
                )
        except (OSError, ValueError):
            if attempt == 3:
                raise
            sleep(1 + attempt)


def extract(cache, member, lead):
    name = f"{member}.t12z.pgrb2a.0p50.f{lead:03}"
    path = cache / (name + ".json")
    result = json.loads(path.read_text()) if path.exists() else {}
    fields = (
        ["rain", "u10", "v10"] if lead == 9 else ["cape", "rain", "mslp", "u10", "v10"]
    )
    if member == "gec00" and lead >= 12:
        fields += ["z500", "t850"]

    def complete(k):
        return k in result and (k != "mslp" or "low_hpa" in result[k])

    if all(complete(k) for k in fields):
        return result
    url = ROOT + name
    body, _ = get(url + ".idx")
    records = [line.split(":") for line in body.decode().splitlines()]

    with tempfile.TemporaryDirectory() as work:
        grib = Path(work) / "field.grb"
        for key in fields:
            if complete(key):
                continue
            ((i, row),) = [
                (j, r) for j, r in enumerate(records) if tuple(r[3:5]) == FIELDS[key]
            ]
            first = int(row[1])
            last = int(records[i + 1][1]) - 1 if i + 1 < len(records) else None
            raw, modified = get(url, first, last)
            if (
                raw[:4] != b"GRIB"
                or raw[-4:] != b"7777"
                or int.from_bytes(raw[8:16], "big") != len(raw)
                or modified >= CUTOFF
            ):
                raise ValueError((url, modified, key, "intégrité/disponibilité"))
            grib.write_bytes(raw)
            keys = "dataDate,dataTime,perturbationNumber,startStep,endStep,units"
            info = subprocess.check_output(
                ["grib_get", "-p", keys, "-F", "%.6f", "-l", "45,359,1", grib],
                text=True,
            ).split()
            date, cycle, num, begin, end = map(int, info[:5])
            if (date, cycle, num, end) != (20260724, 1200, int(member[-2:]), lead):
                raise ValueError((name, info))
            result[key] = dict(
                value=float(info[-1]),
                start=begin,
                end=end,
                units=" ".join(info[5:-1]),
                sha256=hashlib.sha256(raw).hexdigest(),
                offset=first,
                bytes=len(raw),
                published=modified,
            )
            if key in ("z500", "t850", "mslp"):
                content = subprocess.check_output(["grib_get_data", "-F", "%.4f", grib])
                lat, lon, val = np.loadtxt(io.BytesIO(content), skiprows=1, unpack=True)
                x = ((lon + 180) % 360) - 180
                ok = (x >= -50) & (x <= 30) & (lat >= 30) & (lat <= 72)
                order = np.lexsort((x[ok], lat[ok]))
                grid = val[ok][order].reshape(85, 161)
                if key == "t850":
                    grid -= 273.15
                if key == "mslp":
                    grid /= 100
                if key == "mslp":
                    # Minimum du secteur Nord-Atlantique, avec contrôle du bord.
                    sector = grid[54:77, 64:129]  # 57..68° N, 18° O..14° E
                    iy, ix = np.unravel_index(np.argmin(sector), sector.shape)
                    result[key].update(
                        low_hpa=round(float(sector[iy, ix]), 3),
                        lon_min=-18 + float(ix) / 2,
                        lat_min=57 + float(iy) / 2,
                        bord=int(iy in (0, 22) or ix in (0, 64)),
                    )
                if member == "gec00":
                    np.save(cache / (name + "." + key + ".npy"), grid.astype("float32"))
    path.write_text(json.dumps(result))
    return result


def write_csv(name, rows):
    with (OUT / name).open("w", newline="") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=list(dict.fromkeys(k for r in rows for k in r)),
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)


def run(cache):
    cache.mkdir(parents=True, exist_ok=True)
    members = ["gec00", *[f"gep{i:02}" for i in range(1, 31)]]
    jobs = [(m, l) for l in range(9, 34, 3) for m in members]
    with ThreadPoolExecutor(max_workers=8) as pool:
        out = dict(
            zip(jobs, pool.map(lambda job: extract(cache, *job), jobs), strict=True)
        )
    points = []
    inventory = []
    for (m, l), record in out.items():
        name = f"{m}.t12z.pgrb2a.0p50.f{l:03}"
        for field, v in record.items():
            inventory.append({"object": name, "field": field, **v})
        if l == 9:
            continue
        r = record["rain"]
        rain = r["value"]
        if r["start"] == l - 6:
            previous = out[m, l - 3]["rain"]
            assert previous["start"] == r["start"]
            rain -= previous["value"]
        elif r["start"] != l - 3:
            raise ValueError((m, l, r))
        # Angle signé le plus court entre deux directions de provenance, convention météo.
        def wind(rec):
            u, v = rec["u10"]["value"], rec["v10"]["value"]
            return np.hypot(u, v), np.degrees(np.arctan2(-u, -v)) % 360

        speed, angle = wind(record)
        before, old_angle = wind(out[m, l - 3])
        turn = (angle - old_angle + 180) % 360 - 180
        points.append(
            dict(
                heure_Paris=(l - 12) + 2,
                echeance_h=l,
                membre=m,
                cape_J_kg=record["cape"]["value"],
                **{
                    k: record["mslp"][k]
                    for k in ("low_hpa", "lon_min", "lat_min", "bord")
                },
                vent_ms=round(speed, 5),
                vent_3h_avant_ms=round(before, 5),
                direction_deg=round(angle, 4),
                rotation_deg=round(turn, 4),
                difference_mm=round(rain, 4),
                pluie_3h_mm=round(rain, 4) if rain >= 0 else "",
            )
        )
    write_csv("membres.csv", points)
    write_csv("inventaire_gefs.csv", inventory)
    fields = {
        k: np.stack(
            [
                np.load(cache / f"gec00.t12z.pgrb2a.0p50.f{l:03}.{k}.npy")
                for l in range(12, 34, 3)
            ]
        )
        for k in ("z500", "t850", "mslp")
    }
    np.savez_compressed(
        OUT / "cartes_gefs.npz",
        lon=np.arange(-50, 30.01, 0.5),
        lat=np.arange(30, 72.01, 0.5),
        **fields,
    )
    print(f"{len(points)} prévisions individuelles, {len(inventory)} champs contrôlés.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    run(parser.parse_args().cache)
