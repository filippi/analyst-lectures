"""Deterministic authored environment, not a weather observation or forecast."""

import json
from pathlib import Path

import metpy.calc as mpcalc
import numpy as np
from metpy.units import units

ROOT = Path(__file__).resolve().parents[2] / "assets/emagramme"


def main():
    p0 = np.array([1000, 950, 900, 850, 825, 800, 775, 750, 700, 650, 600,
                   550, 500, 450, 400, 350, 300, 250, 225, 200, 175, 150])
    t0 = np.array([34, 29.6, 25.1, 20.4, 19, 19.5, 17.5, 15.3, 10, 4, -2,
                   -8.5, -15, -22, -29.5, -37, -45, -53, -56, -58, -58, -56])
    td0 = np.array([16, 14.5, 12.7, 10.5, 7, 3, 0, -2, -6, -10, -15,
                    -19, -24, -30, -38, -44, -51, -60, -64, -68, -72, -78])
    p = np.arange(1000, 149, -5.0)
    t = np.interp(np.log(p), np.log(p0[::-1]), t0[::-1])
    td = np.interp(np.log(p), np.log(p0[::-1]), td0[::-1])
    tv = mpcalc.virtual_temperature_from_dewpoint(p * units.hPa, t * units.degC,
                                                 td * units.degC).to("K").m
    # Geopotential thickness from hydrostatic balance; no invented standard-height mapping.
    dz = (287.04749097718457 / 9.80665) * (tv[1:] + tv[:-1]) / 2 * np.log(p[:-1] / p[1:])
    z = np.r_[0, np.cumsum(dz)]
    np.savetxt(ROOT / "lesson01_synthetic.csv", np.c_[p, t, td, z], delimiter=",",
               header="pressure_hpa,temperature_c,dewpoint_c,height_m", comments="", fmt="%.7f")
    meta = dict(id="L01-SYNTH-001", source="Authored synthetic teaching profile; see generate_synthetic.py",
                time_utc="2026-07-28T12:00:00Z", latitude=44.73, longitude=-0.79,
                kind="synthetic", height_type="geopotential", height_reference="AGL",
                reference_elevation_m=0, time_and_location="Illustrative metadata, not a real event",
                interpolation="Piecewise linear in ln(p), 5 hPa sampling",
                heights="Hydrostatic geopotential thickness using environmental virtual temperature")
    (ROOT / "lesson01_synthetic.json").write_text(json.dumps(meta, indent=2) + "\n")


if __name__ == "__main__":
    main()
