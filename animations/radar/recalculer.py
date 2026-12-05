"""Recalcul indépendant des valeurs de la leçon à partir des 480 tours PAG et des PAM hauts.

Vérifie centres, coordonnées, intensités, encadrements, comptages et empreintes des sources.
"""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

import numpy as np
from pyproj import CRS, Geod, Transformer
from scipy.ndimage import label

from extraire import CENTER, OUT, R, decode, digest, read_table

GEOD = Geod(ellps="WGS84")
CRS_LOCAL = CRS.from_proj4("+proj=aeqd +lat_0=44.70 +lon_0=-0.90 +datum=WGS84 +units=m")
X, Y = np.meshgrid(np.arange(-17, 18) * 1000, np.arange(-17, 18) * 1000)
LON, LAT = Transformer.from_crs(CRS_LOCAL, 4326, always_xy=True).transform(X, Y)
DISK = X**2 + Y**2 <= 12000**2


@lru_cache(maxsize=64)
def grid(lat, lon, alt, el, da, r0, dr, na, nr):
    az, _, dist = GEOD.inv(np.full_like(LON, lon), np.full_like(LAT, lat), LON, LAT)
    arc = dist / R
    r = R * np.sin(arc) / np.cos(np.deg2rad(el) + arc)
    col = np.floor((r - r0) / dr).astype(int)
    if np.any((col < 0) | (col >= nr)):
        raise ValueError("Grille hors portée")
    row = np.rint((az % 360) / da).astype(int) % int(na)
    slant = r0 + (col + 0.5) * dr
    height = (
        alt + np.sqrt(R**2 + slant**2 + 2 * R * slant * np.sin(np.deg2rad(el))) - R
    )
    return row, col, height


def sweep(header, values):
    _, lat, lon, alt, el, da, r0, dr, na, nr = header
    row, col, height = grid(*header[1:])
    # Traiter le raccord 359°/0° avant la connexité en coordonnées polaires.
    middle = row[row.shape[0] // 2, row.shape[1] // 2]
    shift = int(na) // 2 - middle
    shifted = (row + shift) % int(na)
    indices = np.arange(max(0, shifted.min() - 1), min(int(na), shifted.max() + 2))
    first = max(0, col.min() - 1)
    subset = values[(indices - shift) % int(na), first : col.max() + 2]
    masks = {}
    for level in (5, 10):
        groups, n = label(subset >= level, np.ones((3, 3)))
        count = np.bincount(groups.ravel(), minlength=n + 1)
        yy, xx = np.nonzero(groups)
        low, high = np.full(n + 1, int(na)), np.full(n + 1, -1)
        np.minimum.at(low, groups[yy, xx], yy)
        np.maximum.at(high, groups[yy, xx], yy)
        keep = (count >= 3) & (high > low)
        keep[0] = False
        masks[level] = keep[groups[shifted - indices[0], col - first]]
    return el, values[row, col], height, masks


def summit(stacks, level):
    best = None
    for station, tours in stacks.items():
        tours.sort(key=lambda t: t[0])
        for i in range(1, len(tours)):
            el, z, h, masks = tours[i]
            ok = DISK & masks[level] & tours[i - 1][3][level]
            if not ok.any():
                continue
            peak = h[ok].max()
            if best and peak <= best["centre_m_MSL"]:
                continue
            yy, xx = np.where(ok & np.isclose(h, peak))
            k = np.lexsort((X[yy, xx] ** 2 + Y[yy, xx] ** 2, -z[yy, xx]))[0]
            idx = yy[k], xx[k]
            best = dict(
                centre_m_MSL=round(peak, 1),
                radar=station,
                angle_deg=el,
                dbz=z[idx],
                longitude=round(LON[idx], 5),
                latitude=round(LAT[idx], 5),
                centre_superieur_sous_seuil_m_MSL="",
                dbz_superieur="",
                sommet_interpole_local_m_MSL="",
            )
            if i + 1 < len(tours):
                _, upper, hu, _ = tours[i + 1]
                upper_z = upper[idx]
                if upper_z < level:
                    gap = hu[idx] - peak
                    best.update(
                        centre_superieur_sous_seuil_m_MSL=round(hu[idx], 1),
                        dbz_superieur=upper_z,
                    )
                    if upper_z >= 0 and gap <= 3000:
                        best["sommet_interpole_local_m_MSL"] = round(
                            peak + gap * (z[idx] - level) / (z[idx] - upper_z), 1
                        )
    return best


def native_counts(header, values):
    _, lat, lon, alt, el, da, r0, dr, na, nr = header
    radius = r0 + (np.arange(int(nr)) + 0.5) * dr
    h = np.sqrt(R**2 + radius**2 + 2 * R * radius * np.sin(np.deg2rad(el))) - R
    ground = R * np.arcsin(radius * np.cos(np.deg2rad(el)) / (R + h))
    az, _, d = GEOD.inv(lon, lat, *CENTER)
    rays = np.arange(int(na)) * da
    ii = np.where(abs(ground - d) <= 12000 + dr)[0]
    jj = np.where(
        abs((rays - az + 180) % 360 - 180) <= np.degrees(np.arcsin(12200 / d)) + da
    )[0]
    yy, xx = np.meshgrid(jj, ii, indexing="ij")
    lons, lats, _ = GEOD.fwd(
        np.full(xx.shape, lon), np.full(xx.shape, lat), rays[yy], ground[xx]
    )
    _, _, dist = GEOD.inv(
        lons, lats, np.full_like(lons, CENTER[0]), np.full_like(lats, CENTER[1])
    )
    z = values[yy, xx][dist <= 12000]
    return int(np.sum(z >= 5)), int(np.sum(z >= 10)), np.nanmax(z)


def verify(archive, reader, tables):
    manifest = read_table(OUT / "volumes.csv")
    expected = read_table(OUT / "sommets.csv")
    assert len(manifest) == 480 and len(expected) == 80
    by_volume = defaultdict(list)
    for row in manifest:
        by_volume[row["volume_utc"]].append(row)
    for time, rows in by_volume.items():
        stacks = defaultdict(list)
        for row in rows:
            path = archive / row["source"]
            assert digest(path) == row["sha256"], path
            header, values = decode(reader, tables, path, "z")
            assert (
                datetime.fromtimestamp(header[0], timezone.utc).isoformat()
                == row["balayage_utc"]
            )
            if header[4] < 89:
                stacks[row["radar"]].append(sweep(header, values))
        for row in (r for r in expected if r["volume_utc"] == time):
            result = summit(stacks, int(row["seuil_dBZ"]))
            assert bool(result) == bool(row["centre_m_MSL"])
            for key, actual in (result or {}).items():
                if isinstance(actual, str):
                    assert row[key] == actual, (time, key, actual, row[key])
                else:
                    assert abs(float(row[key]) - actual) < 0.00001, (
                        time,
                        key,
                        actual,
                        row[key],
                    )
    for row in read_table(OUT / "portes_hautes.csv"):
        path = archive / row["source"]
        assert digest(path) == row["sha256"]
        result = native_counts(*decode(reader, tables, path, "z"))
        assert result == tuple(
            float(row[k]) for k in ("portes_5dBZ", "portes_10dBZ", "max_dBZ")
        )
    print("80 diagnostics et 4 comptages natifs vérifiés depuis les archives.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "reader", "tables"):
        parser.add_argument(name, type=Path)
    verify(**vars(parser.parse_args()))
