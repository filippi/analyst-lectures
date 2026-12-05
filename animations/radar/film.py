"""Scène Manim du cours radar. Les temps proviennent du rendu effectif."""
import json
import os
from pathlib import Path
import numpy as np
from manim import (
    Arrow,
    Circle,
    DashedLine,
    Dot,
    FadeIn,
    Group,
    ImageMobject,
    Line,
    ORIGIN,
    PI,
    Rectangle,
    Rotate,
    Scene,
    Sector,
    Text,
    UP,
    VGroup,
    WHITE,
    linear,
)
from radar.planches import plate
from radar.scenario import CHAPTERS

INK, BLUE, GREY, PALE = "#213540", "#246c90", "#566c78", "#d4dfe3"


def label(value, size, x, y, color=INK, bold=False, max_width=14.5):
    m = Text(
        value,
        font="Helvetica",
        font_size=size,
        color=color,
        weight="BOLD" if bold else "NORMAL",
    )
    if m.width > max_width:
        m.scale_to_fit_width(max_width)
    return m.move_to([x, y, 0])


class LectureRadar(Scene):
    def antenna(self, step):
        center = np.array([-2.4, 0.15, 0])
        rings = VGroup(
            *[
                Circle(radius=r, color=PALE, stroke_width=2).move_to(center)
                for r in (0.64, 1.28, 1.92)
            ]
        )
        axis = DashedLine(center, center + 2.25 * UP, color=GREY)
        north = label("N", 18, center[0], 2.42)
        legend = (
            ("Une impulsion", "Distance = c × délai / 2"),
            ("Un tour", "Échantillonner les azimuts"),
            ("Le tour suivant", "L’antenne change d’élévation"),
        )[step]
        drawing = VGroup(
            rings,
            axis,
            north,
            label(legend[0], 35, 2.4, 0.6, BLUE, True, 5.1),
            label(legend[1], 24, 2.4, -0.14, GREY, max_width=5.1),
            Dot(center, color=INK),
        )
        beam = VGroup(
            Sector(
                radius=1.92,
                angle=0.13,
                start_angle=0.45,
                fill_color=BLUE,
                fill_opacity=0.30,
                stroke_width=0,
            ),
            Line(ORIGIN, 1.95 * np.array([np.cos(0.52), np.sin(0.52), 0]), color=BLUE),
        ).shift(center)
        self.add(drawing, beam)
        if step == 0:
            pulse = Dot(center, color="#b86a29", radius=0.075)
            self.play(
                pulse.animate.shift(1.70 * np.array([np.cos(0.52), np.sin(0.52), 0])),
                run_time=1.5,
            )
            self.play(pulse.animate.move_to(center), run_time=1.5)
            drawing.add(pulse)
        else:
            self.play(
                Rotate(beam, -2 * PI, about_point=center, rate_func=linear),
                run_time=3.0,
            )
        return Group(drawing, beam)

    def doppler(self, step):
        site = np.array([-4.9, 0.0, 0.0])
        start = np.array([1.5, 0.0, 0.0])
        motion = np.array([(-1.7, 0, 0), (1.7, 0, 0), (0, 1.7, 0)][step])
        axis = DashedLine(site, [5.6, 0, 0], color=GREY)
        sign = ("+8 m/s", "−8 m/s", "0 m/s")[step]
        drawing = VGroup(
            axis,
            Dot(site, color=INK),
            label("Radar", 25, site[0], -0.45),
            label("Axe du faisceau", 23, -2.5, 0.42, GREY),
            label("Composante radiale    " + sign, 33, 1.1, -1.45, BLUE, True),
        )
        target = Dot(start, radius=0.12, color="#b86a29")
        arrow = Arrow(start, start + motion, buff=0, color=BLUE)
        self.add(drawing, arrow, target)
        self.play(target.animate.shift(motion), run_time=2.3, rate_func=linear)
        return Group(drawing, arrow, target)

    def construct(self):
        self.camera.background_color = WHITE
        timeline = []
        for i, ch in enumerate(CHAPTERS, 1):
            start = self.time
            chapter = label(
                f"LECTURE DU RADAR     /     SAUMOS, 25 JUILLET 2026     /     {i:02} SUR {len(CHAPTERS)}",
                20,
                0,
                4.03,
                BLUE,
                True,
            )
            title = label(ch.title, 43, 0, 3.38, INK, True)
            src = label(ch.source, 23, 0, 2.76, GREY)
            self.play(FadeIn(chapter), FadeIn(title), FadeIn(src), run_time=0.6)
            for j, (question, answer) in enumerate(ch.steps):
                self.clear()
                self.add(chapter, title, src)
                step_start = self.time
                q = label(question, 32, 0, -2.62, BLUE, True)
                a = label(answer, 26, 0, -3.28)
                ticks = VGroup(
                    *[
                        Rectangle(
                            width=1.1,
                            height=0.048,
                            fill_opacity=1,
                            fill_color=BLUE if k <= j else PALE,
                            stroke_width=0,
                        ).move_to([(k - 1) * 1.24, -3.95, 0])
                        for k in range(3)
                    ]
                )
                self.play(FadeIn(q), FadeIn(ticks), run_time=0.45)
                if ch.visual == "balayage":
                    graphic = self.antenna(j)
                elif ch.visual == "projection":
                    graphic = self.doppler(j)
                elif ch.visual == "série":
                    # Avancer réellement d’un volume de cinq minutes à la fois.
                    first = (0, 50, 90)[j]
                    last = (45, 85, 195)[j]
                    for minute in range(first, last + 1, 5):
                        graphic = (
                            ImageMobject(plate("série", minute))
                            .scale_to_fit_width(13.45)
                            .move_to([0, 0.12, 0])
                        )
                        self.add(graphic)
                        self.wait(0.20)
                        if minute < last:
                            self.remove(graphic)
                else:
                    graphic = (
                        ImageMobject(plate(ch.visual, j))
                        .scale_to_fit_width(13.45)
                        .move_to([0, 0.12, 0])
                    )
                    self.play(FadeIn(graphic), run_time=0.6)
                self.wait(1.7)
                self.play(FadeIn(a, shift=UP * 0.08), run_time=0.55)
                self.wait(max(0, 11.8 - (self.time - step_start)))
                self.remove(graphic, q, a, ticks)
            self.clear()
            timeline.append([ch.id, start, self.time])
        Path(os.environ["RADAR_TIMING"]).write_text(json.dumps(timeline))
