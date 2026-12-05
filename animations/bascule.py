"""Vue en plan idéalisée. Les positions et durées sont schématiques."""
import numpy as np
from manim import (
    Arrow, Create, DashedVMobject, Dot, FadeIn, Line, Scene,
    Transform, VGroup, VMobject, RIGHT, UP, linear,
)

INK, BLUE, GREEN, GOLD = "#314D5E", "#287BA2", "#00836D", "#E6AD32"
PAPER, GRID = "#F2F6F5", "#D5E0DF"
# Coordonnées communes aux deux panneaux, dans le sens de parcours de la lisière.
RIM = [(-2.15, -.20), (-1.84, .09), (-1.20, .30), (-.34, .49),
       (.52, .66), (1.22, .67), (1.87, .48), (2.12, .17),
       (2.02, -.13), (1.46, -.43), (.68, -.65), (-.22, -.72),
       (-1.13, -.64), (-1.88, -.44)]


def path(points, shift, closed=False):
    coords = [np.array([x + shift, y, 0.]) for x, y in points]
    if closed:
        coords.append(coords[0])
    return VMobject().set_points_smoothly(coords)


def wind(shift, vertical=False):
    direction = UP if vertical else RIGHT
    centre = shift * RIGHT + 2.15 * UP
    return Arrow(centre - direction * .73, centre + direction * .73,
                 buff=0, color=BLUE, stroke_width=8, max_tip_length_to_length_ratio=.32)


class Bascule(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        # Un quadrillage commun facilite la lecture du déplacement relatif.
        for x in np.arange(-6.5, 6.6, .5):
            self.add(Line([x,-3,0], [x,3,0], color=GRID, stroke_width=.65))
        for y in np.arange(-3, 3.1, .5):
            self.add(Line([-6.5,y,0], [6.5,y,0], color=GRID, stroke_width=.65))
        self.add(Line([0,-3.1,0], [0,3.1,0], color=INK, stroke_width=1.5))
        left, right = -3.25, 3.25
        outlines = VGroup()
        for centre in [left, right]:
            outlines.add(path(RIM, centre, True).set_fill("#E9DAB9", .74).set_stroke(INK, 4))
        head = Dot([left+2.12,.17,0], radius=.13, color=GOLD).set_stroke(INK, 2)
        initial, turning = wind(left), wind(right)
        self.add(outlines, initial, turning, head)
        self.wait(.8)
        self.play(Transform(turning, wind(right, vertical=True)), run_time=1.35)
        # Seul le flanc désormais sous le vent avance dans ce schéma.
        shifted = list(RIM)
        for i, rise in enumerate((0,.24,.68,1.00,1.12,1.02,.68,.23)):
            x,y = RIM[i]
            shifted[i] = (x, y + rise)
        old = DashedVMobject(path(RIM[:8], right), num_dashes=16).set_stroke(INK, 2)
        new = path(shifted, right, True).set_fill("#C6E3D8", .78).set_stroke(INK, 4)
        self.add(old)
        self.play(Transform(outlines[1], new), run_time=2.1, rate_func=linear)
        self.bring_to_front(old)
        self.play(Create(path(shifted[1:8], right).set_stroke(GREEN, 8)), run_time=.8)
        self.wait(1.4)
