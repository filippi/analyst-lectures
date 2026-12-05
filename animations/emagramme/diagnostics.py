"""MetPy owns thermodynamics. Geometry and animation do not integrate CAPE."""

from dataclasses import dataclass

import metpy.calc as mpcalc
import numpy as np
from metpy.units import units

from .sounding import Sounding


@dataclass
class Diagnostic:
    pressure_hpa: np.ndarray
    environment_c: np.ndarray
    dewpoint_c: np.ndarray
    parcel_c: np.ndarray
    environment_virtual_c: np.ndarray
    parcel_virtual_c: np.ndarray
    lcl_hpa: float | None
    lfc_hpa: float | None
    el_hpa: float | None
    cape_jkg: float
    cin_jkg: float
    lapse_0_3_c_km: float | None
    parcel_type: str = "surface-based"

    def summary(self, sounding):
        result = {"parcel_type": self.parcel_type, "cape_jkg": self.cape_jkg,
                  "cin_jkg": self.cin_jkg, "lapse_0_3_c_km": self.lapse_0_3_c_km,
                  "level_convention": "virtual-temperature LFC/EL, bottom LFC / top EL"}
        for name in ("lcl", "lfc", "el"):
            p = getattr(self, f"{name}_hpa")
            result[f"{name}_hpa"] = p
            result[f"{name}_m_agl"] = sounding.height_at_pressure(p) if p else None
        return result


def finite_value(q):
    value = float(q.magnitude)
    return value if np.isfinite(value) else None


def calculate(s: Sounding) -> Diagnostic:
    p, t, td = s.pressure, s.temperature, s.dewpoint
    lcl_p, _ = mpcalc.lcl(p[0], t[0], td[0])
    # Insert LCL and sample densely in log-pressure for smooth, physically sampled paths.
    pp = np.sort(np.unique(np.r_[p.magnitude, np.geomspace(p[0].m, p[-1].m, 360),
                                 lcl_p.m if p[-1].m < lcl_p.m < p[0].m else []]))[::-1]
    pq = pp * units.hPa
    te = np.interp(np.log(pp), np.log(p.m[::-1]), t.m[::-1]) * units.degC
    de = np.interp(np.log(pp), np.log(p.m[::-1]), td.m[::-1]) * units.degC
    parcel = mpcalc.parcel_profile(pq, t[0], td[0]).to("degC")
    env_virtual = mpcalc.virtual_temperature_from_dewpoint(pq, te, de)
    w0 = mpcalc.saturation_mixing_ratio(p[0], td[0])
    wp = np.where(pp >= lcl_p.m, w0.m, mpcalc.saturation_mixing_ratio(pq, parcel).m)
    parcel_virtual = mpcalc.virtual_temperature(parcel, wp * units.dimensionless)
    # This is exactly the virtual-temperature convention used internally by cape_cin.
    # Pass the real starting dewpoint explicitly, not a default virtual-T dewpoint.
    lfc_p, _ = mpcalc.lfc(pq, env_virtual, de, parcel_virtual,
                         dewpoint_start=td[0], which="bottom")
    el_p, _ = mpcalc.el(pq, env_virtual, de, parcel_virtual, which="top")
    cape, cin = mpcalc.cape_cin(pq, te, de, parcel, which_lfc="bottom", which_el="top")
    z = s.height_agl.m
    lapse = (float(np.interp(0, z, t.m) - np.interp(3000, z, t.m)) / 3
             if z[0] <= 1 and z[-1] >= 3000 else None)
    return Diagnostic(pp, te.m, de.m, parcel.m, env_virtual.to("degC").m,
                      parcel_virtual.to("degC").m, finite_value(lcl_p), finite_value(lfc_p),
                      finite_value(el_p), float(cape.m), float(cin.m), lapse)


def buoyancy_regions(d: Diagnostic, positive: bool):
    """Return signed pieces on the *virtual*-temperature diagram, with exact zero crossings.

    CAPE extends LFC to EL (or sounding top); CIN surface to LFC.
    No floating polygons, no arbitrary temperature/pressure stretching.
    """
    if d.lfc_hpa is None:
        return []
    p = d.pressure_hpa
    a, b = d.parcel_virtual_c, d.environment_virtual_c
    delta = a - b
    crossing = np.where(delta[:-1] * delta[1:] < 0)[0]
    extra = []
    for i in crossing:
        f = -delta[i] / (delta[i + 1] - delta[i])
        extra.append(np.exp(np.log(p[i]) + f * np.log(p[i + 1] / p[i])))
    lo, hi = ((d.el_hpa or p[-1], d.lfc_hpa) if positive else (d.lfc_hpa, p[0]))
    pp = np.sort(np.unique(np.r_[p, extra, lo, hi]))[::-1]
    aa = np.interp(np.log(pp), np.log(p[::-1]), a[::-1])
    bb = np.interp(np.log(pp), np.log(p[::-1]), b[::-1])
    mask = ((pp <= hi + 1e-7) & (pp >= lo - 1e-7)
            & (((aa - bb) >= -1e-8) if positive else ((aa - bb) <= 1e-8)))
    regions = []
    for ids in np.split(np.flatnonzero(mask), np.where(np.diff(np.flatnonzero(mask)) > 1)[0] + 1):
        if len(ids) >= 2:
            regions.append((pp[ids], aa[ids], bb[ids]))
    return regions
