"""Constituer le paquet pédagogique depuis les extraits locaux documentés du RETEX."""
import argparse
import csv
from datetime import datetime, timedelta
import gzip
import hashlib
import json
from pathlib import Path
from urllib.parse import urlencode

from netCDF4 import Dataset
import numpy as np
from collecter_gefs import OUT, write_csv


def read(path, separator=","):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=separator))


def run(data):
    sources = []

    def source(path, origin, url):
        sources.append(
            dict(
                fichier=str(path.relative_to(data)),
                producteur=origin,
                distribution=url,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            )
        )

    base = data / "climatologie"
    rows = [
        r
        for r in read(base / "anomalies_1991_2020.csv")
        if r["station"] == "BORDEAUX-MERIGNAC"
        and r["fenetre"] == "30j"
        and r["champ"] in ("TX", "RR")
    ]
    write_csv("climat.csv", rows)
    for r in read(base / "sources.csv"):
        sources.append(
            dict(
                fichier=r["ressource"],
                producteur="Météo-France",
                distribution=r["url"],
                sha256=r["sha256_archive"],
            )
        )
    base = data / "synoptique"
    dates = [f"202607{day:02}_12UTC" for day in range(18, 26)]
    dates.extend(["20260725_00UTC", "20260725_06UTC", "20260725_18UTC"])
    fields = {k: [] for k in ("z500", "mslp", "t850")}
    for date in dates:
        path = base / "champs" / (date + ".nc")
        with Dataset(path) as ds:
            order = np.argsort(ds["latitude"][:])
            x = ds["longitude"][:]
            y = ds["latitude"][:][order]
            for k in fields:
                fields[k].append(np.asarray(ds[k][:])[order])
        source(
            path,
            "ECMWF / Copernicus Climate Change Service, ERA5T",
            "https://storage.googleapis.com/gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3/.zmetadata",
        )
    np.savez_compressed(OUT / "analyses.npz", dates=dates, lon=x, lat=y, **fields)
    coast = base / "fond_natural_earth.json"
    lines = [
        line
        for line in json.loads(coast.read_text())
        if any(-51 <= x <= 31 and 29 <= y <= 73 for x, y in line)
    ]
    (OUT / "fond.json").write_text(json.dumps(lines, separators=(",", ":")) + "\n")
    source(
        coast,
        "Natural Earth 1:110m",
        "https://www.naturalearthdata.com/downloads/110m-cultural-vectors/",
    )
    obs_path = data / "stations/H_Gironde_20260721_20260802.csv.gz"
    obs = {
        r["AAAAMMJJHH"]: r for r in read(obs_path, ";") if r["NUM_POSTE"] == "33281001"
    }
    source(
        obs_path,
        "Météo-France",
        "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/HOR/H_33_latest-2025-2026.csv.gz",
    )
    locs = [
        (44.92, -1.04),
        (44.78, -0.94),
        (44.85, -0.82),
        (44.69, -0.85),
        (44.83, -0.69),
        (44.89, -1.20),
    ]
    names = [
        "Saumos",
        "Blagon",
        "Souge",
        "Marcheprime",
        "Bordeaux-Mérignac",
        "Le Porge",
    ]
    fields = [
        "temperature_2m",
        "relative_humidity_2m",
        "wind_speed_10m",
        "wind_direction_10m",
        "wind_gusts_10m",
    ]
    rows = []
    obs_rows = []
    for h in range(0, 24, 3):
        issue = datetime(2026, 7, 24, 22) + timedelta(hours=h)
        valid = issue + timedelta(hours=2)
        cutoff = issue - timedelta(hours=6)
        cycle = cutoff.replace(hour=cutoff.hour // 6 * 6)
        path = data / "arome/cycles" / (cycle.strftime("%Y%m%d_%HUTC") + ".json")
        query = dict(
            latitude=",".join(str(a) for a, b in locs),
            longitude=",".join(str(b) for a, b in locs),
            hourly=",".join(fields),
            models="meteofrance_arome_france_hd",
            run=cycle.strftime("%Y-%m-%dT%H:00"),
            forecast_days=2,
            timezone="GMT",
            cell_selection="nearest",
            elevation=",".join(["nan"] * 6),
        )
        if not any(r["fichier"] == str(path.relative_to(data)) for r in sources):
            source(
                path,
                "Météo-France / AROME-France HD",
                "https://single-runs-api.open-meteo.com/v1/forecast?"
                + urlencode(query),
            )
        for name, obj in zip(names, json.loads(path.read_text()), strict=True):
            i = obj["hourly"]["time"].index(valid.strftime("%Y-%m-%dT%H:00"))
            assert obj["hourly_units"]["wind_speed_10m"] == "km/h"
            rows.append(
                dict(
                    bulletin_Paris=h,
                    validite_Paris=h + 2,
                    cycle_UTC=cycle.isoformat(timespec="hours"),
                    validite_UTC=valid.isoformat(timespec="hours"),
                    echeance_h=int((valid - cycle).total_seconds() / 3600),
                    site=name,
                    lat=obj["latitude"],
                    lon=obj["longitude"],
                    **{k: obj["hourly"][k][i] for k in fields},
                )
            )
        r = obs[valid.strftime("%Y%m%d%H")]
        use = ("T", "U", "DD", "FF", "FXI", "PMER", "RR1")
        obs_rows.append(
            dict(
                heure_Paris=h + 2,
                station="33281001",
                **{k: r[k] if r["Q" + k] in ("0", "1") else "" for k in use},
            )
        )
    write_csv("arome.csv", rows)
    write_csv("station.csv", obs_rows)
    write_csv("sources_retex.csv", sources)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    run(parser.parse_args().data)
