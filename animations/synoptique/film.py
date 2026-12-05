"""Film silencieux, séquences Manim et repères temporels réels."""
import json
import os
import textwrap
from pathlib import Path

from manim import (
    Scene,
    Text,
    SVGMobject,
    ImageMobject,
    VGroup,
    Rectangle,
    Dot,
    Line,
    FadeIn,
    LaggedStart,
    UP,
    RIGHT,
    WHITE,
)
from synoptique.parcours import ROOT, BRIEFS, chapters
from synoptique.planches import panel, BLUE, INK, SOFT

FONT = "Helvetica"


def text(s, size, x, y, color=INK, bold=False, width=14.75):
    obj = Text(
        s, font=FONT, font_size=size, weight="BOLD" if bold else "NORMAL", color=color
    )
    if obj.width > width:
        obj.scale_to_fit_width(width)
    return obj.move_to([x, y, 0])


def iconline(brief):
    cards = VGroup()
    for i, (icon, name) in enumerate(zip(brief.icons, brief.labels)):
        img = SVGMobject(
            str(ROOT / "assets/pictos" / (icon + ".svg"))
        ).scale_to_fit_height(0.49)
        title = text(name, 24, 0, 0, BLUE, True, 3.8)
        cards.add(
            VGroup(img, title)
            .arrange(RIGHT, buff=0.13)
            .move_to([(i - 1) * 4.7, -2.62, 0])
        )
    return cards


class LireSituation(Scene):
    def graphic(self, kind, step):
        return (
            ImageMobject(panel(kind, step))
            .scale_to_fit_width(14.55)
            .move_to([0, 0.36, 0])
        )

    def construct(self):
        self.camera.background_color = WHITE
        timeline = []
        for i, ch in enumerate(chapters()):
            start = self.time
            brief = next((b for b in BRIEFS if ch.id == f"h{b.hour:02}"), None)
            source = (
                "BULLETIN RECONSTITUÉ   ·   HEURE DE PARIS"
                if brief
                else {
                    "climat": "MESURES AU POSTE   ·   BORDEAUX-MÉRIGNAC",
                    "blocage": "RECONSTRUCTION A POSTERIORI   ·   ERA5T",
                    "cartes": "PRÉVISION ARCHIVÉE   ·   CONTRÔLE GEFS",
                    "arrivee": "HUIT CARTES   ·   MÊME CYCLE GEFS",
                    "ensemble": "PRÉVISION ARCHIVÉE   ·   31 MEMBRES GEFS",
                    "verifier": "VÉRIFICATION A POSTERIORI   ·   STATION ET RADAR",
                    "transmettre": "EXERCICE   ·   BULLETIN DE 15 H",
                }[ch.id]
            )
            header = VGroup(
                text(
                    f"SAUMOS    /    25 JUILLET 2026     ·     {source}",
                    19,
                    0,
                    4.12,
                    BLUE,
                    True,
                ),
                text(ch.title, 39, 0, 3.53, INK, True),
            )
            for j, line in enumerate(ch.text):
                self.clear()
                self.add(header)
                beat = self.time
                if brief:
                    kind = ("bulletin", "local", "votes")[j]
                    graphic = self.graphic(kind, brief.hour // 3)
                    self.play(FadeIn(graphic), run_time=0.7)
                    cards = iconline(brief)
                    self.play(
                        LaggedStart(
                            *[FadeIn(c, shift=UP * 0.10) for c in cards], lag_ratio=0.28
                        ),
                        run_time=1.1,
                    )
                elif ch.id in ("blocage", "ensemble", "arrivee") and j == 1:
                    # Animation de champs réellement datés, sans interpolation temporelle.
                    seq = range(5) if ch.id == "blocage" else range(8)
                    for n in seq:
                        graphic = self.graphic(
                            "blocage"
                            if ch.id == "blocage"
                            else ("arrivee" if ch.id == "arrivee" else "pistes"),
                            n,
                        )
                        self.add(graphic)
                        self.wait(0.7)
                        if n != seq[-1]:
                            self.remove(graphic)
                else:
                    kind, step = {
                        "climat": ("climat", j),
                        "blocage": ("blocage", (0, 4, 6)[j]),
                        "cartes": ("cartes", j),
                        "arrivee": ("arrivee", (1, 4, 7)[j]),
                        "ensemble": (("pistes", "pistes", "ensemble")[j], (0, 7, 0)[j]),
                        "verifier": ("verification", j),
                        "transmettre": (("bulletin", "votes", "local")[j], 5),
                    }[ch.id]
                    graphic = self.graphic(kind, step)
                    self.play(FadeIn(graphic), run_time=0.7)
                if not brief:
                    sub = (
                        "Mesures stationnelles   ·   mêmes dates de référence"
                        if ch.id == "climat"
                        else {
                            "blocage": "En ocre, les cases où le gradient méridien de Z500 s’inverse selon le test.",
                            "arrivee": "D situe le minimum de pression intérieur à la fenêtre nord-européenne.",
                            "cartes": "Maille girondine   ·   45° N, 1° O",
                            "ensemble": "Un membre compte une fois pour chaque critère.",
                            "verifier": "Les mesures sont introduites après la prévision.",
                            "transmettre": "Saumos   ·   fenêtre 15–18 h de Paris",
                        }[ch.id]
                    )
                    self.add(text(sub, 24, 0, -2.62, SOFT))
                self.play(
                    FadeIn(
                        text(
                            textwrap.fill(
                                line,
                                width=99,
                                break_long_words=False,
                                break_on_hyphens=False,
                            ),
                            27,
                            0,
                            -3.41,
                            INK,
                            True,
                        )
                    ),
                    run_time=0.55,
                )
                if brief:
                    markers = VGroup()
                    for k in range(8):
                        xx = -3.2 + k * 0.91
                        markers.add(
                            Dot(
                                [xx, -4.04, 0],
                                radius=0.055,
                                color=BLUE if k == brief.hour // 3 else "#c6d3d8",
                            )
                        )
                    self.add(markers)
                self.wait(max(0, (12.4 if brief else 12.0) - (self.time - beat)))
            timeline.append([ch.id, start, self.time])
            self.clear()
        Path(os.environ["SYNOPTIQUE_TIMING"]).write_text(json.dumps(timeline))
