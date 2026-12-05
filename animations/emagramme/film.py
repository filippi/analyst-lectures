"""Lecture française sans voix. Géométrie, thermodynamique et cas observés."""

import json
import csv
import os
from pathlib import Path

import metpy.calc as mpcalc
import numpy as np
from manim import (
    LEFT,
    Arrow,
    Circle,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    GrowArrow,
    Indicate,
    Line,
    MoveAlongPath,
    Rectangle,
    ImageMobject,
    Transform,
    VGroup,
    VMobject,
    linear,
)
from metpy.units import units

from emagramme import HERE, ASSETS
from emagramme.components.atmospheric_column import atmosphere, parcel_comparison
from emagramme.components.labels import label
from emagramme.components.skewt_panel import SkewTPanel
from emagramme.diagnostics import calculate
from emagramme.base import StoryboardScene
from emagramme.skewt_geometry import SkewTGeometry
from emagramme.sounding import load_sounding
from emagramme.theme import CORAL, GOLD, GRID, MUTED, TEAL, TEXT, VIOLET


class Lesson01(StoryboardScene):
    def construct(self):
        self.loc = json.loads((HERE / "fr.json").read_text())
        self.s = load_sounding(ASSETS / "emagramme/lesson01_synthetic.csv")
        self.d = calculate(self.s)
        self.diagram = "emagram"
        self.g = SkewTGeometry(
            rotation=0 if self.diagram == "emagram" else 35,
            t_min=-85 if self.diagram == "emagram" else -35,
            p_bottom=float(self.s.pressure.m[0]),
            p_top=max(150, float(self.s.pressure.m[-1])),
        )
        self.panel = SkewTPanel(self.g, self.d, self.loc)
        self.grid = self.panel.grid()
        self.guides = self.panel.adiabats()
        self.t = self.panel.curve(self.d.environment_c, color=CORAL)
        self.td = self.panel.curve(self.d.dewpoint_c, color=TEAL)
        self.parcel = self.panel.curve(self.d.parcel_c, color=GOLD)
        self.legend = self.panel.legend()
        self.levels = VGroup()
        self.setup_identity(self.loc)
        self.chart_added = False
        self.parcel_added = False
        self.virtual = False
        self.actual_timeline = []
        self.values = self.formatted_values()
        for i, raw in enumerate(self.loc["segments"]):
            segment = {
                k: (v.format(**self.values) if isinstance(v, str) else v)
                for k, v in raw.items()
            }
            start = self.time
            self.editorial(segment, i)
            getattr(self, "show_" + segment["id"])()
            # Pauses de lecture réglées sur le temps du film, indépendantes de tout son.
            end = sum(item["seconds"] for item in self.loc["segments"][: i + 1])
            remaining = end - self.time
            if remaining < 0:
                raise ValueError(f"Séquence trop longue : {segment['id']}")
            self.wait(remaining, frozen_frame=True)
            self.actual_timeline.append((segment["id"], start, self.time))
        Path(os.environ["EMAGRAMME_TIMING"]).write_text(
            json.dumps(self.actual_timeline)
        )

    def formatted_values(self):
        values = {
            "surface_t": f"{self.s.temperature.m[0]:g}",
            "surface_td": f"{self.s.dewpoint.m[0]:g}",
            "cape": f"{self.d.cape_jkg:,.0f}".replace(",", " "),
            "cin": f"{self.d.cin_jkg:.0f}".replace("-", "−"),
        }
        for name in ("lcl", "lfc", "el"):
            p = getattr(self.d, name + "_hpa")
            z = self.s.height_at_pressure(p) if p else None
            values[name + "_hpa"] = f"{p:.0f}" if p else self.loc["not_defined"]
            values[name + "_km"] = (
                f"{z / 1000:.2f}" if z is not None else self.loc["not_defined"]
            )
        return values

    def ensure_chart(self, parcel=False):
        if not self.chart_added:
            self.play(Create(self.grid), FadeIn(self.guides), run_time=1.5)
            self.play(
                Create(self.t), Create(self.td), FadeIn(self.legend), run_time=1.8
            )
            self.chart_added = True
        if parcel and not self.parcel_added:
            new_legend = self.panel.legend(parcel=True)
            self.play(
                Create(self.parcel), Transform(self.legend, new_legend), run_time=2
            )
            self.parcel_added = True

    def level(self, name, color):
        p = getattr(self.d, name + "_hpa")
        if p is None:
            return
        z = self.s.height_at_pressure(p)
        text = f"{name.upper()}  {p:.0f} hPa" + (
            f"  /  {z / 1000:.2f} km AGL" if z is not None else ""
        )
        level = self.panel.level(p, text, color)
        self.play(FadeIn(level), run_time=0.65)
        self.levels.add(level)

    def point_at(self, curve, pressure):
        t = np.interp(np.log(pressure), np.log(self.d.pressure_hpa[::-1]), curve[::-1])
        return self.g.point(t, pressure)

    def show_opening(self):
        self.hero = VGroup()
        for j in range(9):
            xx = -6.4 + j * 0.70
            self.hero.add(
                Line(
                    [xx, -2.65, 0],
                    [xx + 0.9, 2.55, 0],
                    color=GRID,
                    stroke_width=0.65,
                    stroke_opacity=0.35,
                )
            )
        column = atmosphere(self.loc, center=(-3.45, -0.85, 0), width=5.6, height=3.5)
        self.hero.add(column)
        air = label("Atmosphère traversée par le ballon", 22, TEXT).move_to(
            [-3.45, 2.22, 0]
        )
        self.hero.add(air)
        self.play(FadeIn(self.hero), run_time=1.4)
        balloon = Dot([-4.9, -1.65, 0], color=TEAL, radius=0.10)
        self.play(FadeIn(balloon), run_time=0.5)
        path = Line(balloon.get_center(), [-3.1, 1.65, 0])
        self.play(MoveAlongPath(balloon, path), run_time=3.0)
        self.opening_balloon = balloon
        self.right_add(
            label(self.loc["credits"], 20, TEXT, width=5.4).move_to([4.1, -1.65, 0])
        )

    def show_profile(self):
        self.play(FadeOut(self.hero), FadeOut(self.opening_balloon), run_time=0.7)
        self.ensure_chart()
        self.right_add(atmosphere(self.loc))

    def show_formats(self):
        name = self.loc["diagram_name_" + self.diagram]
        self.right_add(
            label(name, 33, GOLD).move_to([4.1, -1.3, 0]),
            label(self.loc["same_data"], 18, MUTED).move_to([4.1, -2.1, 0]),
        )
        # Morph the coordinate system AND every curve, never the physical data.
        from dataclasses import replace

        alternate = replace(
            self.g,
            rotation=35 if self.diagram == "emagram" else 0,
            t_min=-35 if self.diagram == "emagram" else -85,
        )
        for geometry in (alternate, self.g):
            panel = SkewTPanel(geometry, self.d, self.loc)
            old_grid, old_guides = self.grid, self.guides
            self.play(
                FadeOut(old_grid),
                FadeOut(old_guides),
                Transform(self.t, panel.curve(self.d.environment_c, color=CORAL)),
                Transform(self.td, panel.curve(self.d.dewpoint_c, color=TEAL)),
                run_time=2,
            )
            self.remove(*old_grid.get_family(), *old_guides.get_family())
            self.grid, self.guides = panel.grid(), panel.adiabats()
            self.play(FadeIn(self.grid), FadeIn(self.guides), run_time=0.7)
            self.wait(1, frozen_frame=True)

    def show_axes(self):
        if not self.chart_added:
            if hasattr(self, "hero"):
                self.play(FadeOut(self.hero), run_time=0.5)
            self.ensure_chart()
        p = 500
        point = self.point_at(self.d.environment_c, p)
        y = point[1]
        scan = Line(
            [self.g.left, y, 0],
            [self.g.left + self.g.width, y, 0],
            color=TEXT,
            stroke_opacity=0.7,
            stroke_width=1.2,
        )
        isotherm = self.panel.curve(
            np.full_like(self.d.pressure_hpa, -15), color=CORAL, width=1.6
        )
        marker = Dot(point, radius=0.055, color=TEXT)
        self.play(Create(scan), Create(isotherm), FadeIn(marker), run_time=1.2)
        self.right_add(
            label("500 hPa", 34, TEXT).move_to([3.6, -1.13, 0]),
            label("−15 °C", 38, CORAL).move_to([3.6, -1.9, 0]),
        )
        self.play(Indicate(marker, color=CORAL, scale_factor=2), run_time=1.2)
        self.hold(scan, isotherm, marker)

    def show_curves(self):
        self.play(Indicate(self.t, color=CORAL, scale_factor=1), run_time=1.3)
        self.play(Indicate(self.td, color=TEAL, scale_factor=1), run_time=1.3)
        # A horizontal comparison, not horizontal distance interpreted as water content.
        p = 850
        a = self.point_at(self.d.dewpoint_c, p)
        b = self.point_at(self.d.environment_c, p)
        connector = Line(a, b, color=TEXT, stroke_width=2)
        self.play(Create(connector), run_time=0.8)
        self.right_add(self.panel.grid_key())
        self.hold(connector)

    def show_layers(self):
        y1, y2 = self.g.point(0, 825)[1], self.g.point(0, 800)[1]
        band = Rectangle(
            width=self.g.width,
            height=y2 - y1 + 0.06,
            fill_color=VIOLET,
            fill_opacity=0.32,
            stroke_color=VIOLET,
            stroke_width=1.4,
        ).move_to([self.g.left + self.g.width / 2, (y1 + y2) / 2, 0])
        self.play(FadeIn(band), run_time=0.8)
        lapse = label(
            f"0–3 km AGL  /  {self.d.lapse_0_3_c_km:.2f} °C km⁻¹", 21, GOLD, width=5.1
        ).move_to([4.1, -1.08, 0])
        self.right_add(
            lapse,
            label("825 → 800 hPa", 29, VIOLET).move_to([4.1, -1.86, 0]),
            label("19.0 → 19.5 °C", 24, TEXT).move_to([4.1, -2.44, 0]),
        )
        self.play(Indicate(band, color=VIOLET, scale_factor=1), run_time=1)
        self.hold(band)

    def show_parcel(self):
        self.ensure_chart(parcel=True)
        self.right_add(
            parcel_comparison(self.loc, caption=False),
            label(self.loc["model_note"], 11, GOLD, width=5.3).move_to(
                [4.22, -2.95, 0]
            ),
        )
        marker = Dot(
            self.g.point(self.d.parcel_c[0], self.d.pressure_hpa[0]),
            color=GOLD,
            radius=0.065,
        )
        self.add(marker)
        path = VMobject().set_points_as_corners(
            self.g.point(self.d.parcel_c, self.d.pressure_hpa)
        )
        self.play(MoveAlongPath(marker, path, rate_func=linear), run_time=7)
        self.hold(marker)

    def parcel_motion(self, start, end, duration=6):
        pp = np.geomspace(start, end, 100)
        tt = np.interp(
            np.log(pp), np.log(self.d.pressure_hpa[::-1]), self.d.parcel_c[::-1]
        )
        path = VMobject().set_points_as_corners(self.g.point(tt, pp))
        marker = Dot(path.get_start(), color=GOLD, radius=0.065)
        self.add(marker)
        self.play(MoveAlongPath(marker, path, rate_func=linear), run_time=duration)
        self.hold(marker)

    def show_dry(self):
        self.parcel_motion(self.d.pressure_hpa[0], self.d.lcl_hpa or 770)
        self.right_add(
            label("−9.8 °C / km", 37, GOLD).move_to([4.1, -1.38, 0]),
            label(self.loc["dry"], 19, MUTED).move_to([4.1, -2.15, 0]),
        )

    def show_lcl(self):
        self.level("lcl", TEAL)
        self.parcel_motion(self.d.pressure_hpa[0], self.d.lcl_hpa or 770)
        self.right_add(
            label(self.values["lcl_km"] + " km AGL", 38, TEAL).move_to([4.1, -1.35, 0]),
            label(self.loc["height_note"], 12, MUTED, width=5.2).move_to(
                [4.1, -2.15, 0]
            ),
        )

    def show_moist(self):
        self.parcel_motion(self.d.lcl_hpa or 770, 350)
        self.right_add(
            label(self.loc["moist"], 26, TEAL).move_to([4.1, -1.28, 0]),
            label("−dT / dz  ≠  9.8 °C km⁻¹", 25, GOLD, width=5.2).move_to(
                [4.1, -2.1, 0]
            ),
        )

    def show_buoyancy(self):
        tv = self.panel.curve(self.d.environment_virtual_c, color=CORAL)
        pv = self.panel.curve(self.d.parcel_virtual_c, color=GOLD)
        axis = label(self.loc["virtual_temperature_axis"], 14, MUTED).move_to(
            self.grid[-1]
        )
        self.play(
            Transform(self.t, tv),
            Transform(self.parcel, pv),
            FadeOut(self.guides),
            Transform(self.grid[-1], axis),
            self.td.animate.set_stroke(opacity=0.13),
            Transform(self.legend, self.panel.legend(virtual=True)),
            run_time=1.6,
        )
        self.virtual = True
        self.right_add(
            parcel_comparison(self.loc, caption=False),
            label(self.loc["virtual_note"], 12, MUTED, width=5.3).move_to(
                [4.1, -2.91, 0]
            ),
        )
        p = 450
        a = self.point_at(self.d.environment_virtual_c, p)
        b = self.point_at(self.d.parcel_virtual_c, p)
        pair = VGroup(
            Dot(a, color=CORAL, radius=0.055),
            Dot(b, color=GOLD, radius=0.055),
            Arrow(
                a,
                b,
                buff=0.03,
                color=GOLD,
                stroke_width=2,
                max_tip_length_to_length_ratio=0.12,
            ),
        )
        self.play(FadeIn(pair), run_time=0.8)
        self.play(Indicate(pair, scale_factor=1.05), run_time=1.2)
        self.hold(pair)

    def show_lfc(self):
        self.level("lfc", GOLD)
        self.right_add(
            label(self.values["lfc_km"] + " km AGL", 38, GOLD).move_to([4.1, -1.28, 0]),
            label(self.loc["level_note"], 12, MUTED, width=5.3).move_to([4.1, -2.1, 0]),
        )

    def show_el(self):
        self.level("el", MUTED)
        self.right_add(
            label(self.values["el_km"] + " km AGL", 38, TEXT).move_to([4.1, -1.28, 0]),
            label(self.loc["height_note"], 12, MUTED, width=5.3).move_to(
                [4.1, -2.1, 0]
            ),
        )

    def show_cin(self):
        self.cin_area = self.panel.areas(False)
        self.play(FadeIn(self.cin_area), run_time=1.5)
        self.right_add(
            label(self.values["cin"], 69, VIOLET).move_to([3.6, -1.5, 0]),
            label("J kg⁻¹", 25, MUTED).move_to([5.35, -1.75, 0]),
            label(self.loc["energy_note"], 12, MUTED, width=5.3).move_to(
                [4.1, -2.6, 0]
            ),
        )

    def show_cape(self):
        self.cape_area = self.panel.areas(True)
        self.play(FadeIn(self.cape_area), run_time=1.8)
        self.right_add(
            label(self.values["cape"], 65, CORAL).move_to([3.5, -1.5, 0]),
            label("J kg⁻¹", 25, MUTED).move_to([5.6, -1.75, 0]),
            label(self.loc["energy_note"], 12, MUTED, width=5.3).move_to(
                [4.1, -2.6, 0]
            ),
        )

    def show_plume(self):
        self.play(
            self.cin_area.animate.set_opacity(0.17),
            self.cape_area.animate.set_opacity(0.17),
            run_time=0.7,
        )
        diagram = atmosphere(self.loc, center=(4.15, -1.95, 0), height=1.8, plume=True)
        self.right_add(diagram)

    def show_evidence(self):
        # An evidence chain replaces the graph: less simultaneous information.
        self.play(
            FadeOut(self.boundary),
            FadeOut(self.eddies),
            FadeOut(self.boundary_arrows),
            run_time=0.8,
        )
        self.evidence = VGroup()
        headings = ["potential", "triggers", "observations", "implications"]
        colors = [GOLD, VIOLET, TEAL, CORAL]
        for i, (key, color) in enumerate(zip(headings, colors, strict=True)):
            y = 2.31 - i * 1.32
            num = label(f"0{i + 1}", 36, color).move_to([-6.3, y, 0])
            title = label(self.loc[key], 15, color, width=5.7).move_to(
                [-5.64, y + 0.15, 0], aligned_edge=LEFT
            )
            body = label(self.loc["evidence_cards"][i], 19, TEXT, width=5.7).move_to(
                [-5.64, y - 0.27, 0], aligned_edge=LEFT
            )
            row = VGroup(num, title, body)
            self.play(FadeIn(row, shift=np.array([0, -0.1, 0])), run_time=0.7)
            self.evidence.add(row)
        self.right_add(atmosphere(self.loc))

    def show_reading(self):
        self.play(self.evidence.animate.set_opacity(0.3), run_time=0.6)
        self.right_add(
            label("T / Td", 34, CORAL).move_to([2.5, -1.4, 0]),
            label("→", 30, MUTED).move_to([3.75, -1.4, 0]),
            label("?", 42, GOLD).move_to([4.6, -1.4, 0]),
            label("→", 30, MUTED).move_to([5.4, -1.4, 0]),
            label("✓", 40, TEAL).move_to([6.3, -1.4, 0]),
        )

    def show_ending(self):
        self.play(FadeOut(self.evidence), run_time=0.7)
        finale = VGroup()
        for n, (key, color) in enumerate(
            zip(["lcl", "lfc", "el"], [TEAL, GOLD, MUTED], strict=True)
        ):
            y = 1.88 - n * 1.2
            finale.add(label(key.upper(), 30, color).move_to([-6.15, y, 0]))
            finale.add(
                label(self.values[key + "_km"] + " km AGL", 31, TEXT).move_to(
                    [-3.55, y, 0]
                )
            )
        finale.add(
            label(
                "CIN  "
                + self.values["cin"]
                + "    /    CAPE  "
                + self.values["cape"]
                + " J kg⁻¹",
                22,
                GOLD,
                width=6.8,
            ).move_to([-3.85, -2.0, 0])
        )
        self.finale = finale
        self.play(FadeIn(finale), run_time=1)
        self.right_add(
            label("Appliquer à deux sondages réels", 18, TEAL, width=5.4).move_to(
                [4.1, -1.45, 0]
            ),
            label(self.loc["source"], 11, MUTED, width=5.4).move_to([4.1, -2.2, 0]),
            label(self.loc["credits"], 18, TEXT, width=5.4).move_to([4.1, -2.8, 0]),
        )

    def show_fire_source(self):
        self.play(
            FadeOut(self.levels),
            FadeOut(self.cin_area),
            FadeOut(self.cape_area),
            FadeIn(self.guides),
            Transform(
                self.grid[-1],
                label(self.loc["temperature"], 14, MUTED).move_to(self.grid[-1]),
            ),
            Transform(self.t, self.panel.curve(self.d.environment_c, color=CORAL)),
            Transform(self.parcel, self.panel.curve(self.d.parcel_c, color=GOLD)),
            self.td.animate.set_stroke(opacity=1),
            Transform(self.legend, self.panel.legend(parcel=True)),
            run_time=1.2,
        )
        self.heat_curves = VGroup()
        self.heat_levels = VGroup()
        self.heat_label = label(
            self.loc["source_heat"].format(delta=0), 24, GOLD
        ).move_to([4.1, -2.87, 0])
        self.right_add(
            atmosphere(self.loc, center=(4.1, -1.45, 0), height=1.05), self.heat_label
        )
        pp = self.d.pressure_hpa * units.hPa
        for delta, color in ((3, "#AA6632"), (6, "#BA4133")):
            warm = (
                mpcalc.parcel_profile(
                    pp,
                    self.s.temperature[0] + delta * units.delta_degC,
                    self.s.dewpoint[0],
                )
                .to("degC")
                .m
            )
            curve = self.panel.curve(warm, color=color, width=2.6)
            source_arrow = Arrow(
                self.g.point(self.d.parcel_c[0], pp.m[0]),
                self.g.point(warm[0], pp.m[0]),
                buff=0,
                color=color,
                stroke_width=3,
                max_tip_length_to_length_ratio=0.22,
            )
            self.play(
                Create(curve),
                GrowArrow(source_arrow),
                Transform(
                    self.heat_label,
                    label(
                        self.loc["source_heat"].format(delta=delta), 24, color
                    ).move_to(self.heat_label),
                ),
                run_time=3,
            )
            self.heat_curves.add(curve, source_arrow)
        self.right_add(
            label(self.loc["ambient_fixed"], 14, MUTED, width=5.2).move_to(
                [4.1, -3.17, 0]
            )
        )

    def show_fire_moisture(self):
        for delta, color in ((0, GOLD), (6, "#BA4133")):
            p, _ = mpcalc.lcl(
                self.s.pressure[0],
                self.s.temperature[0] + delta * units.delta_degC,
                self.s.dewpoint[0],
            )
            level = self.panel.level(
                float(p.m), f"LCL +{delta} °C  /  {p.m:.0f} hPa", color
            )
            self.play(FadeIn(level), run_time=1)
            self.heat_levels.add(level)
        t0, td0 = float(self.s.temperature.m[0]), float(self.s.dewpoint.m[0])
        self.right_add(
            label(f"T : {t0:g} → {t0 + 6:g} °C", 32, CORAL).move_to([4.1, -1.32, 0]),
            label(f"Td : {td0:g} → {td0:g} °C", 32, TEAL).move_to([4.1, -2.0, 0]),
            label(self.loc["heat_only"], 12, MUTED, width=5.3).move_to([4.1, -2.8, 0]),
        )

    def show_boundary_layer(self):
        self.play(
            FadeOut(
                VGroup(
                    self.grid,
                    self.guides,
                    self.t,
                    self.td,
                    self.parcel,
                    self.legend,
                    self.heat_curves,
                    self.heat_levels,
                )
            ),
            run_time=0.8,
        )
        self.boundary = VGroup()
        self.boundary.add(
            atmosphere(
                self.loc, center=(-3.3, -0.15, 0), width=5.8, height=3.8, plume=True
            )
        )
        cap = Line([-6.1, 0.95, 0], [-0.6, 0.95, 0], color=VIOLET, stroke_width=3)
        self.boundary.add(
            cap, label(self.loc["inversion"], 16, VIOLET).move_to([-5.1, 1.22, 0])
        )
        self.play(FadeIn(self.boundary), run_time=1.2)
        self.eddies = VGroup()
        for j in range(5):
            x = -4.0 + 0.34 * j
            y = -1.65 + 0.49 * j
            blob = Circle(
                radius=0.19 + 0.10 * j,
                stroke_width=0,
                fill_color=CORAL,
                fill_opacity=0.24 - j * 0.025,
            ).move_to([x, y, 0])
            self.play(FadeIn(blob), run_time=0.6)
            self.eddies.add(blob)
        arrows = VGroup()
        for yy in (-0.9, -0.15, 0.55):
            arrows.add(
                Arrow(
                    [-5.7, yy, 0],
                    [-3.8, yy, 0],
                    color=TEAL,
                    buff=0.07,
                    stroke_width=2,
                    max_tip_length_to_length_ratio=0.1,
                ),
                Arrow(
                    [-0.85, yy, 0],
                    [-2.5, yy, 0],
                    color=TEAL,
                    buff=0.07,
                    stroke_width=2,
                    max_tip_length_to_length_ratio=0.1,
                ),
            )
        self.play(FadeIn(arrows), run_time=1)
        self.boundary_arrows = arrows
        self.right_add(
            label(self.loc["mixing"], 23, TEAL, width=5.2).move_to([4.1, -1.4, 0]),
            label(self.loc["local_layer"], 12, MUTED, width=5.3).move_to(
                [4.1, -2.2, 0]
            ),
        )

    def source_tag(self, text):
        updated = label(text, 15, MUTED).move_to([-7.15, -4.12, 0], aligned_edge=LEFT)
        self.play(Transform(self.kind, updated), run_time=0.6)

    def show_downdraft(self):
        self.play(FadeOut(self.finale))
        self.source_tag("Profil observé · Phoenix · archives Wyoming · calcul SHARPpy")
        path = ASSETS / "sondages/diagrammes/74626-201306301200.png"
        from PIL import Image

        with Image.open(path) as im:
            # Agrandir le diagramme principal et ses axes pour lire la descente.
            region = im.crop(
                (0, int(im.height * 0.10), int(im.width * 0.66), int(im.height * 0.94))
            )
            self.observed = ImageMobject(np.array(region.convert("RGB")))
        self.observed.scale_to_fit_height(5.85).move_to([-3.25, 0.02, 0])
        self.play(FadeIn(self.observed))
        self.right_add(
            label("DCAPE   1 879 J/kg", 31, VIOLET).move_to([4.14, -1.3, 0]),
            label("115 km entre la station et le feu", 19, MUTED).move_to(
                [4.14, -2.15, 0]
            ),
        )
        self.wait(3)
        self.right_add(
            label("Pointillés violets · descente saturée", 17, VIOLET).move_to(
                [4.14, -2.9, 0]
            )
        )

    def show_saumos(self):
        self.play(FadeOut(self.observed))
        self.source_tag("Profil observé · Bordeaux-Mérignac · données Météo-France")
        with (ASSETS / "saumos/merignac-20260724.csv").open() as stream:
            rows = [r for r in csv.DictReader(stream) if int(r["z_max_m"]) <= 4000]

        def xy(t, z):
            return np.array([-6.1 + (t + 30) * 0.088, -2.35 + z * 0.00115, 0])

        graph = VGroup()
        for z in range(0, 4001, 1000):
            graph.add(
                Line(xy(-30, z), xy(40, z), color=GRID, stroke_width=1),
                label(f"{z//1000} km", 17, MUTED).next_to(xy(-30, z), LEFT, buff=0.08),
            )
        for t in range(-30, 41, 10):
            graph.add(label(str(t), 15, MUTED).move_to(xy(t, -220)))
        graph.add(
            label("Température (°C)", 17, TEXT).move_to([-3.2, -2.95, 0]),
            label("Altitude au-dessus du niveau de la mer", 19, TEXT).move_to(
                [-3.2, 2.85, 0]
            ),
        )
        curves = VGroup()
        for field, color in (("T_median_C", CORAL), ("Td_median_C", TEAL)):
            coords = [xy(float(r[field]), float(r["z_median_m"])) for r in rows]
            curves.add(VMobject().set_points_as_corners(coords).set_stroke(color, 3.8))
        self.play(FadeIn(graph), Create(curves), run_time=3)
        self.practice_graph = VGroup(graph, curves)
        self.right_add(
            label("T   température", 20, CORAL).move_to([3.95, -1.12, 0]),
            label("Td   point de rosée", 20, TEAL).move_to([3.95, -1.59, 0]),
        )
        self.wait(3)
        for low, position in ((1000, -2.15), (2750, -2.75)):
            r = next(r for r in rows if int(r["z_min_m"]) == low)
            z = float(r["z_median_m"])
            mark = Line(
                xy(float(r["Td_median_C"]), z),
                xy(float(r["T_median_C"]), z),
                color=GOLD,
                stroke_width=4,
            )
            self.play(Create(mark), run_time=0.8)
            self.practice_graph.add(mark)
            val = r["ecart_median_K"].replace(".", ",")
            self.right_add(
                label(
                    f"{low}–{low+250} m   ·   écart médian {val} °C",
                    19,
                    GOLD,
                    width=5.45,
                ).move_to([4.15, position, 0])
            )

    def show_observations(self):
        self.play(FadeOut(self.practice_graph))
        self.source_tag("Observation · Aqua / MODIS · NASA EOSDIS GIBS · nord en haut")
        image = ImageMobject(str(ASSETS / "saumos/aqua-20260724.jpg"))
        image.scale_to_fit_height(5.45).move_to([-3.25, 0.25, 0])
        self.play(FadeIn(image), run_time=1.8)
        self.right_add(
            label("11 h 15 UTC  ·  lâcher du ballon", 21, TEAL).move_to(
                [4.08, -1.24, 0]
            )
        )
        self.wait(2)
        self.right_add(
            label(
                "15 h 00 UTC  ·  signalement du pyroCu", 21, CORAL, width=5.35
            ).move_to([4.1, -2.03, 0])
        )
        self.right_add(
            label("Image à gauche · mosaïque quotidienne", 16, MUTED).move_to(
                [4.10, -2.75, 0]
            )
        )
