"""Conceptual diagrams, always labelled as such. No inferred plume heights."""

import numpy as np
from manim import Arrow, Circle, CubicBezier, Line, Polygon, VGroup

from ..theme import CORAL, GOLD, GRID, MUTED, TEAL
from .labels import label


def atmosphere(locale, center=(4.3, -1.75, 0), width=4.7, height=1.65, plume=False):
    x, y, _ = center
    group = VGroup()
    for i in range(6):
        yy = y - height / 2 + i * height / 5
        group.add(Line([x - width / 2, yy, 0], [x + width / 2, yy, 0],
                       color=GRID, stroke_width=.8, stroke_opacity=.5))
    ground = y - height / 2
    group.add(Line([x - width / 2, ground, 0], [x + width / 2, ground, 0],
                   color=MUTED, stroke_width=1))
    # Restrained geometric flame: explanatory heat source, not a particle effect.
    group.add(Polygon([x - .22, ground, 0], [x - .30, ground + .22, 0],
                      [x - .08, ground + .61, 0], [x + .03, ground + .30, 0],
                      [x + .19, ground + .43, 0], [x + .26, ground + .13, 0],
                      [x + .17, ground, 0], fill_color=CORAL, fill_opacity=.9, stroke_width=0))
    group.add(Polygon([x - .09, ground, 0], [x - .05, ground + .30, 0],
                      [x + .11, ground + .06, 0], fill_color=GOLD, fill_opacity=1,
                      stroke_width=0))
    for side in (-1, 1):
        group.add(CubicBezier([x + side * .12, ground + .38, 0],
                              [x + side * .36, ground + .8, 0],
                              [x + side * .48 + .20, ground + 1.2, 0],
                              [x + side * .77 + .45, ground + height, 0],
                              stroke_color=MUTED, stroke_opacity=.55, stroke_width=2))
    group.add(label(locale["schematic"], 12, MUTED).move_to([x, ground - .28, 0]))
    if plume:
        for side in (-1, 1):
            group.add(Arrow([x + side * 1.8, ground + .9, 0],
                            [x + side * .48, ground + .9, 0], color=TEAL,
                            buff=.08, stroke_width=2, max_tip_length_to_length_ratio=.15))
        group.add(Arrow([x - 1.8, ground + height + .28, 0],
                        [x + 1.6, ground + height + .28, 0], color=MUTED,
                        buff=.1, stroke_width=1.5, max_tip_length_to_length_ratio=.06))
    return group


def parcel_comparison(locale, sign=1, center=(4.3, -1.85, 0), caption=True):
    x, y, _ = center
    group = VGroup()
    for j, color in enumerate((CORAL, GOLD)):
        xx = x - 1.1 + 2.2 * j
        group.add(Circle(radius=.48, color=color, stroke_width=2,
                         fill_opacity=.08, fill_color=color).move_to([xx, y, 0]))
        # Same physical schematic volume; less mass shown for positively buoyant parcel.
        count = 9 if j == 0 else (6 if sign > 0 else 12)
        for i in range(count):
            angle = i * 2.39996
            r = .32 * np.sqrt((i + .5) / count)
            group.add(Circle(radius=.025, stroke_width=0, fill_opacity=.8,
                             fill_color=color).move_to([xx + r * np.cos(angle),
                                                        y + r * np.sin(angle), 0]))
    group.add(Arrow([x + 1.1, y + sign * .53, 0], [x + 1.1, y + sign * 1.02, 0],
                    buff=0, color=GOLD, stroke_width=2))
    group.add(label("Tv", 18, CORAL).move_to([x - 1.1, y - .76, 0]))
    group.add(label("Tv", 18, GOLD).move_to([x + 1.1, y - .76, 0]))
    if caption:
        group.add(label(locale["schematic"], 12, MUTED).move_to([x, y - 1.1, 0]))
    return group
