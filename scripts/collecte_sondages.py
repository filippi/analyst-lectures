"""Rechercher des ascensions observées pour les repères de assets/sondages/cas.csv.
Usage: python scripts/collecte_sondages.py --cache /tmp/sondages [--mf /dossier/json].
Les extraits normalisés sont utilisés hors ligne par animations/sondages.py.
"""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from functools import lru_cache
import zipfile
import html
import json
from math import asin, cos, radians, sin, sqrt
from pathlib import Path
import re
import subprocess
from threading import Lock
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/sondages"
IGRA = "https://www.ncei.noaa.gov/pub/data/igra/igra2-station-list.txt"
WY = "https://weather.uwyo.edu/wsgi/sounding?"
MF = "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/OBS/RS/"
HEAD = ["p_hPa", "z_m", "T_C", "Td_C", "dir_deg", "vent_ms"]
LOCKS = [Lock() for _ in range(47)]


def distance(y, x, a, b):
    return 12742 * asin(
        min(
            1,
            sqrt(
                sin(radians(a - y) / 2) ** 2
                + cos(radians(y)) * cos(radians(a)) * sin(radians(b - x) / 2) ** 2
            ),
        )
    )


def fetch(url, dest):
    with LOCKS[hash(str(dest)) % len(LOCKS)]:
        if not dest.exists():
            subprocess.run(
                [
                    "curl",
                    "-fsSL",
                    "--retry",
                    "2",
                    "--max-time",
                    "25",
                    url,
                    "-o",
                    str(dest) + ".part",
                ],
                check=True,
            )
            Path(str(dest) + ".part").replace(dest)
    return dest.read_text()


def number(field):
    try:
        return float(field)
    except ValueError:
        return None


def wyoming(obs, wmo, cache, source):
    stamp = obs.strftime("%Y%m%d%H")
    query = {
        "datetime": obs.strftime("%Y-%m-%d %H:00:00"),
        "id": wmo,
        "type": "TEXT:LIST",
    }
    if source:
        query["src"] = source
    url = WY + urlencode(query)
    try:
        body = fetch(url, cache / f"{wmo}-{stamp}-{source or 'auto'}.html")
    except subprocess.CalledProcessError as error:
        if error.returncode == 22:  # Archive sans bulletin pour cette requête
            return None
        raise
    header = re.search(r"<H1>(.*?)</H1>", body, re.I | re.S)
    profile = re.search(r"<PRE>(.*?)</PRE>", body, re.I | re.S)
    if not (
        header
        and profile
        and wmo in header[1]
        and obs.strftime("%H UTC %d %b %Y").lower() in header[1].lower()
    ):
        return
    latlon = re.search(r"Latitude:\s*([-\d.]+)\s+Longitude:\s*([-\d.]+)", body, re.I)
    site = re.search(r"<H3>(.*?)</H3>", body, re.I | re.S)
    if not latlon or not site:
        return
    block = profile[1]
    units = next((x for x in block.splitlines() if "hPa" in x), "")
    wind_unit = units[49:56].strip()
    if wind_unit not in ("knot", "knots", "kt", "m/s"):
        return
    rows = []
    for line in block.splitlines():
        p, z, t, td, dr, sp = [number(line[i : i + 7]) for i in (0, 7, 14, 21, 42, 49)]
        if p is None or z is None:
            continue
        if sp is not None and wind_unit != "m/s":
            sp *= 0.51444444
        rows.append([p, z, t, td, dr, sp])
    elev = re.search(r"Station Elevation</TD>\s*<TD[^>]*>([-\d.]+)", body, re.I)
    therm = [row for row in rows if None not in row[:4]]
    if (
        len(therm) < 14
        or therm[-1][0] > 400
        or min(row[0] for row in rows if row[2] is not None) > 250
        or not elev
        or abs(therm[0][1] - float(elev[1])) > 150
    ):
        return
    return dict(
        station=html.unescape(site[1]).strip(),
        wmo=wmo,
        lat=float(latlon[1]),
        lon=float(latlon[2]),
        altitude=float(elev[1]),
        utc=obs.isoformat(timespec="minutes"),
        horloge="cycle nominal",
        url=url,
        archive="University of Wyoming",
        rows=rows,
    )


def merignac(obs, cache, mf):
    date = obs.strftime("%Y/%m/%d/")
    name = obs.strftime("07510.%Y%m%d%H.json")
    url = MF + date + name
    body = (
        (mf / name).read_text()
        if mf and (mf / name).exists()
        else fetch(url, cache / name)
    )
    ascent = next(b for b in json.loads(body) if b["metadata"]["direction"] == "upward")
    meta = ascent["metadata"]
    site = meta["station"]
    lev = ascent["levels"]
    fields = [a["name"] for a in lev["properties"]]
    rows = []
    for row in lev["observations"]:
        vals = [row[fields.index(k)] for k in ("p_niv", "geop", "t", "td", "dd", "ff")]
        if vals[0] is None or vals[1] is None:
            continue
        vals[0] /= 100
        for i in (2, 3):
            if vals[i] is not None:
                vals[i] -= 273.15
        rows.append(vals)
    return dict(
        station=site["name"],
        wmo="07510",
        lat=site["lat"],
        lon=site["lon"],
        altitude=site["alti"],
        utc=meta["date"],
        horloge="lâcher observé",
        url=url,
        archive="Météo-France",
        rows=rows,
    )


def lisbon(obs, cache):
    # Archive IGRA v2, colonnes fixes. Altitude interpolée en log(p) entre
    # niveaux géopotentiels observés, hauteur de la station au niveau sol.
    import math
    import numpy as np

    name = "POM00008536-data.txt.zip"
    url = "https://www.ncei.noaa.gov/pub/data/igra/data/data-por/" + name
    dest = cache / name
    if not dest.exists():
        subprocess.run(
            ["curl", "-fsSL", "--retry", "2", url, "-o", str(dest)], check=True
        )
    station = next(
        r
        for r in (cache / "stations.txt").read_text().splitlines()
        if r.startswith("POM00008536 ")
    )
    altitude = float(station[31:37])
    marker = "#POM00008536 " + obs.strftime("%Y %m %d %H")
    with zipfile.ZipFile(dest) as arc, arc.open(arc.namelist()[0]) as stream:
        for raw in stream:
            h = raw.decode()
            if h.startswith(marker):
                break
        else:
            raise ValueError(f"Sondage IGRA manquant : {marker}")
        rows = []
        for _ in range(int(h[32:36])):
            line = next(stream).decode()

            def get(a, b, flag=None):
                val = int(line[a:b])
                return (
                    None
                    if val in (-9999, -8888) or (flag and line[flag] == "X")
                    else val
                )

            pressure, z, t, dep, dr, speed = (
                get(9, 15, 15),
                get(16, 21, 21),
                get(22, 27, 27),
                get(34, 39),
                get(40, 45),
                get(46, 51),
            )
            if pressure:
                if line[1] == "1" and z is None:
                    z = altitude
                rows.append(
                    [
                        pressure / 100,
                        z,
                        t / 10 if t is not None else None,
                        (t - dep) / 10 if t is not None and dep is not None else None,
                        dr,
                        speed / 10 if speed is not None else None,
                    ]
                )
    anchors = sorted((math.log(p), z) for p, z, *_ in rows if z is not None)
    xp, zp = zip(*anchors)
    for row in rows:
        if row[1] is None and xp[0] <= math.log(row[0]) <= xp[-1]:
            row[1] = np.interp(math.log(row[0]), xp, zp)
    return dict(
        station="Lisboa / Portela",
        wmo="08536",
        altitude=altitude,
        lat=int(h[55:62]) / 10000,
        lon=int(h[63:71]) / 10000,
        utc=obs.isoformat(timespec="minutes"),
        horloge="cycle nominal",
        archive="NOAA NCEI · IGRA v2",
        url=url,
        rows=[r for r in rows if r[1] is not None],
    )


def save(args):
    cache = args.cache
    cache.mkdir(parents=True, exist_ok=True)
    records = fetch(IGRA, cache / "stations.txt").splitlines()
    names = {r[6:11]: r[41:71].strip() for r in records if r[2:6] == "M000"}
    stations = [
        (r[6:11], float(r[12:20]), float(r[21:30]), int(r[72:76]), int(r[77:81]))
        for r in records
        if r[2:6] == "M000" and r[6:11].isdigit()
    ]
    cases = list(csv.DictReader((OUT / "cas.csv").open(), delimiter=";"))

    @lru_cache(maxsize=None)
    def lookup(stamp, wmo, src):
        return wyoming(stamp, wmo, cache, src)

    def select(case):
        ref = datetime.fromisoformat(case["repere_utc"]).replace(tzinfo=timezone.utc)
        y, x = float(case["lat"]), float(case["lon"])
        times = [ref.replace(hour=12 * (ref.hour // 12), minute=0)]
        times.append(times[0] - timedelta(hours=12))
        if case["id"].startswith("saumos-"):
            data = merignac(times[0], cache, args.mf)
        elif case["id"] == "pedrogao":
            data = lisbon(times[0], cache)  # Station utilisée dans Pinto et al. (2022).
        else:
            sites = sorted(
                (distance(y, x, a, b), w)
                for w, a, b, first, last in stations
                if first <= ref.year <= last and distance(y, x, a, b) <= 500
            )
            data = None
            for stamp in times:
                if (ref - stamp).total_seconds() > 24 * 3600:
                    continue
                for _, wmo in sites[:7]:
                    for source in ("FM35", ""):
                        data = lookup(stamp, wmo, source)
                        if data and distance(y, x, data["lat"], data["lon"]) <= 500:
                            break
                        data = None
                    if data:
                        break
                if data:
                    break
        if not data:
            print("ABSENT", case["id"], flush=True)
            return case["id"], None
        key = data["wmo"] + "-" + re.sub("[^0-9]", "", data["utc"][:16])
        with LOCKS[hash(key) % len(LOCKS)]:
            with (OUT / "profils" / f"{key}.csv").open("w") as stream:
                writer = csv.writer(stream, lineterminator="\n")
                writer.writerow(HEAD)
                writer.writerows(
                    [
                        [None if v is None else round(v, 4) for v in row]
                        for row in data["rows"]
                    ]
                )
        result = {k: v for k, v in data.items() if k != "rows"}
        if result["station"] == "Sounding Indices":
            result["station"] = names[result["wmo"]]
        result["profil"] = key
        print(
            case["id"], key, round(distance(y, x, data["lat"], data["lon"])), flush=True
        )
        return case["id"], result

    (OUT / "profils").mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(max_workers=4) as executor:
        matches = dict(executor.map(select, cases))
    (OUT / "inventaire.json").write_text(
        json.dumps(matches, ensure_ascii=False, indent=2) + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--mf", type=Path)
    save(parser.parse_args())
