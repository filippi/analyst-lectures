import metpy.calc as mpcalc
import numpy as np
from manim import DashedLine, DashedVMobject, Line, Polygon, Rectangle, VGroup, VMobject
from metpy.units import units

from ..diagnostics import buoyancy_regions
from ..theme import BG, CORAL, GOLD, GRID, MUTED, TEAL, VIOLET
from .labels import label


class SkewTPanel:
    def __init__(self, geometry, diagnostic, locale):
        self.d = diagnostic
        self.locale = locale
        self.g = geometry

    def curve(self, temperatures, pressures=None, color=CORAL, width=3, opacity=1):
        pressures = self.d.pressure_hpa if pressures is None else pressures
        return VGroup(*[VMobject().set_points_as_corners(points).set_stroke(
            color, width=width, opacity=opacity)
            for points in self.g.clip_path(temperatures, pressures)])

    def grid(self):
        g = self.g
        group = VGroup()
        group.add(Rectangle(width=g.width, height=g.height, stroke_color=GRID,
                            stroke_width=1).move_to([g.left + g.width / 2,
                                                    g.bottom + g.height / 2, 0]))
        for p in (1000, 900, 800, 700, 600, 500, 400, 300, 200, 150):
            y = g.point(0, p)[1]
            group.add(Line([g.left, y, 0], [g.left + g.width, y, 0],
                           stroke_color="#737E89", stroke_width=1.2, stroke_opacity=.60))
            group.add(label(str(p), size=16, color=MUTED).move_to([g.left - .38, y, 0]))
        pp = np.geomspace(g.p_bottom, g.p_top, 80)
        for t in range(-110, 51, 10):
            group.add(self.curve(np.full_like(pp, t), pp, color="#81949D", width=1.0, opacity=.8))
            if g.t_min <= t <= g.t_max:
                group.add(label(str(t), size=16, color=MUTED).move_to(
                    [g.point(t, 1000)[0], g.bottom - .25, 0]))
        group.add(label(self.locale["pressure"], 13, MUTED).rotate(np.pi / 2).move_to(
            [g.left - .95, g.bottom + g.height / 2, 0]))
        group.add(label(self.locale["temperature"], 14, MUTED).move_to(
            [g.left + g.width / 2, g.bottom - .60, 0]))
        return group

    def adiabats(self):
        pp = np.geomspace(1000, 150, 140) * units.hPa
        group = VGroup()
        for t in range(-20, 101, 20):
            dry = mpcalc.dry_lapse(pp, t * units.degC).to("degC").m
            group.add(self.curve(dry, pp.m, GOLD, .9, .25))
        for t in (0, 10, 20, 30, 40):
            moist = mpcalc.moist_lapse(pp, t * units.degC).to("degC").m
            group.add(self.curve(moist, pp.m, TEAL, .9, .26))
        group.add(self.mixing_lines())
        return group

    def mixing_lines(self):
        """Isohumes: constant saturation mixing ratio, NOT constant RH."""
        group = VGroup()
        pressures = np.geomspace(1000, 400, 110) * units.hPa
        for ratio in (2, 4, 8, 12, 16):
            dewpoint = mpcalc.dewpoint(mpcalc.vapor_pressure(
                pressures, ratio * units("g/kg"))).to("degC").m
            for curve in self.curve(dewpoint, pressures.m, "#609987", 1.2, .8):
                group.add(DashedVMobject(curve, num_dashes=30, dashed_ratio=.5, color="#609987"))
            point = self.g.point(dewpoint[-1], pressures.m[-1])
            if self.g.left < point[0] < self.g.left + self.g.width:
                tag = label(str(ratio), 12, "#386E5C").move_to(point + np.array([0, .15, 0]))
                tag.add_background_rectangle(color=BG, opacity=.85, buff=.035)
                group.add(tag)
        return group

    def level(self, pressure, text, color=GOLD):
        if pressure is None or not self.g.p_top <= pressure <= self.g.p_bottom:
            return VGroup()
        g = self.g
        y = g.point(0, pressure)[1]
        line = DashedLine([g.left, y, 0], [g.left + g.width, y, 0],
                          color=color, stroke_width=1.4, dash_length=.10)
        # Label lives in the plot's otherwise empty left-hand area.
        name = label(text, 16, color, width=3.3)
        name.move_to([g.left + .12, y + .16, 0], aligned_edge=np.array([-1, 0, 0]))
        name.add_background_rectangle(color=BG, opacity=.92, buff=.06)
        return VGroup(line, name)

    def areas(self, positive):
        color = CORAL if positive else VIOLET
        polygons = VGroup()
        for pp, a, b in buoyancy_regions(self.d, positive):
            points = np.vstack([self.g.point(a, pp), self.g.point(b[::-1], pp[::-1])])
            polygons.add(Polygon(*points, stroke_width=0, fill_color=color, fill_opacity=.35))
        return polygons

    def grid_key(self):
        group = VGroup()
        for i, (key, color) in enumerate((("grid_isobars", MUTED),
                                          ("grid_isotherms", MUTED),
                                          ("grid_mixing", "#386E5C"))):
            y = -1.0 - i * .65
            if key == "grid_mixing":
                sample = DashedLine([1.85, y, 0], [2.45, y, 0], color=color,
                                    stroke_width=2, dash_length=.08)
            elif key == "grid_isotherms":
                sample = Line([2.15, y-.18, 0], [2.15, y+.18, 0], color=color, stroke_width=2)
            else:
                sample = Line([1.85, y, 0], [2.45, y, 0], color=color, stroke_width=2)
            group.add(sample, label(self.locale[key], 20, color, width=4.2)
                      .move_to([2.75, y, 0], aligned_edge=np.array([-1, 0, 0])))
        return group

    def legend(self, parcel=False, virtual=False):
        names = [(CORAL, self.locale["temp_legend"]), (TEAL, self.locale["dew_legend"])]
        if virtual:
            names = [(CORAL, "Tv · " + self.locale["temp_legend"].split(" · ")[-1]),
                     (GOLD, "Tv · " + self.locale["parcel_legend"].split(" · ")[0])]
        elif parcel:
            names.append((GOLD, self.locale["parcel_legend"]))
        group = VGroup()
        for i, (color, name) in enumerate(names):
            x = -6.60 + i * (2.65 if not virtual else 3.35)
            group.add(Line([x, 3.08, 0], [x + .26, 3.08, 0], color=color, stroke_width=3))
            group.add(label(name, size=14, color=color, width=2.3).move_to(
                [x + .36, 3.08, 0], aligned_edge=np.array([-1, 0, 0])))
        return group
