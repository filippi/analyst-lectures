"""Strict CSV boundary; pressures in hPa, temperatures in °C, heights in metres."""

import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from metpy.units import units


@dataclass(frozen=True)
class Sounding:
    pressure: object
    temperature: object
    dewpoint: object
    height: object
    metadata: dict

    @property
    def height_agl(self):
        if self.metadata["height_reference"] == "AGL":
            return self.height
        return self.height - self.metadata["reference_elevation_m"] * units.m

    def height_at_pressure(self, pressure_hpa):
        p = self.pressure.magnitude
        if not p[-1] <= pressure_hpa <= p[0]:
            return None
        return float(np.interp(np.log(pressure_hpa), np.log(p[::-1]),
                               self.height_agl.magnitude[::-1]))


def load_sounding(csv_path: str | Path, metadata_path: str | Path | None = None) -> Sounding:
    csv_path = Path(csv_path)
    meta = json.loads(Path(metadata_path or csv_path.with_suffix(".json")).read_text())
    required_meta = {"id", "source", "time_utc", "latitude", "longitude", "kind",
                     "height_type", "height_reference", "reference_elevation_m"}
    if required_meta - meta.keys():
        raise ValueError(f"Missing metadata: {sorted(required_meta - meta.keys())}")
    if meta["kind"] not in {"observed", "model", "synthetic"}:
        raise ValueError("kind must be observed, model or synthetic")
    if meta["height_reference"] not in {"AGL", "MSL"}:
        raise ValueError("height_reference must be AGL or MSL")
    if meta["height_type"] not in {"geometric", "geopotential"}:
        raise ValueError("height_type must be geometric or geopotential")
    if not -90 <= meta["latitude"] <= 90 or not -180 <= meta["longitude"] <= 180:
        raise ValueError("Invalid coordinates")
    if not meta["time_utc"].endswith("Z"):
        raise ValueError("time_utc must explicitly use UTC (Z)")
    a = np.genfromtxt(csv_path, delimiter=",", names=True, encoding="utf-8")
    required = {"pressure_hpa", "temperature_c", "dewpoint_c", "height_m"}
    if required - set(a.dtype.names or ()):
        raise ValueError("CSV requires pressure_hpa, temperature_c, dewpoint_c, height_m")
    if a.ndim != 1 or len(a) < 5:
        raise ValueError("At least five levels are required")
    p, t, td, z = (a[k] for k in ("pressure_hpa", "temperature_c", "dewpoint_c", "height_m"))
    if not all(np.isfinite(v).all() for v in (p, t, td, z)):
        raise ValueError("Missing or non-finite values: supply a complete profile")
    if not np.all(np.diff(p) < 0):
        raise ValueError("Pressure must strictly decrease, with no duplicates")
    if not np.all(np.diff(z) > 0):
        raise ValueError("Height must strictly increase")
    if np.any((p <= 0) | (p > 1100)) or np.any((t < -110) | (t > 65)):
        raise ValueError("Pressure or temperature outside plausible physical range")
    if np.any(td < -130) or np.any(td > t + 0.05):
        raise ValueError("Dewpoint must be plausible and Td <= T (0.05 °C tolerance)")
    s = Sounding(p * units.hPa, t * units.degC, td * units.degC, z * units.m, meta)
    if s.height_agl.magnitude[0] < -1:
        raise ValueError("Profile starts below reference ground")
    return s
