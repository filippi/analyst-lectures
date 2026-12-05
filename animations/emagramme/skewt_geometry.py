"""Skew-T log-P transform identical to Matplotlib/MetPy's display-space skew."""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class SkewTGeometry:
    left: float = -6.60
    bottom: float = -2.80
    width: float = 7.20
    height: float = 5.55
    t_min: float = -35
    t_max: float = 45
    p_bottom: float = 1000
    p_top: float = 150
    rotation: float = 35

    def point(self, temperature_c, pressure_hpa):
        t, p = np.broadcast_arrays(temperature_c, pressure_hpa)
        if np.any(p <= 0):
            raise ValueError("Pressure must be positive")
        y = self.height * np.log(self.p_bottom / p) / np.log(self.p_bottom / self.p_top)
        x = self.width * (t - self.t_min) / (self.t_max - self.t_min)
        x = self.left + x + np.tan(np.deg2rad(self.rotation)) * y
        return np.stack((x, self.bottom + y, np.zeros_like(x)), axis=-1)

    def inverse(self, x, y):
        dy = np.asarray(y) - self.bottom
        t = self.t_min + ((np.asarray(x) - self.left - np.tan(np.deg2rad(self.rotation))
                          * dy) / self.width) * (self.t_max - self.t_min)
        p = self.p_bottom * np.exp(-dy / self.height * np.log(self.p_bottom / self.p_top))
        return t, p

    def clip_path(self, temperatures, pressures):
        """Clip physical polylines at the rectangular viewport (Liang–Barsky)."""
        points = self.point(temperatures, pressures)
        pieces, piece = [], []
        for a, b in zip(points[:-1], points[1:], strict=True):
            dx, dy = (b - a)[:2]
            low, high = 0.0, 1.0
            valid = True
            for den, num in ((-dx, a[0] - self.left),
                             (dx, self.left + self.width - a[0]),
                             (-dy, a[1] - self.bottom),
                             (dy, self.bottom + self.height - a[1])):
                if abs(den) < 1e-12:
                    if num < 0:
                        valid = False
                        break
                elif den < 0:
                    low = max(low, num / den)
                else:
                    high = min(high, num / den)
            if not valid or low > high:
                if len(piece) > 1:
                    pieces.append(np.array(piece))
                piece = []
                continue
            start, end = a + low * (b - a), a + high * (b - a)
            if piece and np.linalg.norm(piece[-1] - start) > 1e-7:
                pieces.append(np.array(piece))
                piece = []
            if not piece:
                piece.append(start)
            piece.append(end)
        if len(piece) > 1:
            pieces.append(np.array(piece))
        return pieces
