"""Parcelle idéalisée et coupe de panache, sans données opérationnelles.

Les pentes imposées illustrent le rapprochement de T et Td. Après saturation,
on prescrit une pente humide illustrative. Le dessin ne résout pas la dynamique.
"""
import numpy as np
from manim import (
    Circle, DashedLine, Dot, Line, Polygon, Scene, Text,
    ValueTracker, VGroup, VMobject, always_redraw, linear,
)

INK, BLUE, GREEN = "#29495B", "#246B97", "#007A67"
GOLD, PAPER, SMOKE = "#AC630D", "#F5F8F7", "#778693"
Z_MAX = 3.5
BASE = (34 - 14) / (9.8 - 1.8)


def temperature(z):
    return 34 - 9.8 * min(z, BASE) - 5.8 * max(0., z - BASE)


def dewpoint(z):
    return 14 - 1.8 * z if z < BASE else temperature(z)


def xy(x, y):
    return np.array([x, y, 0.])


def height(z):
    return -2.72 + 1.56 * z


def graph(t, z):
    return xy(.70 + (t + 10) * .096, height(z))


def label(s, point, size=23, color=INK):
    return Text(s, font="DejaVu Sans", font_size=size, color=color).move_to(point)


def core(z):
    return -4.7 + .30 * z + .08 * z ** 2


class PanachePyroCu(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        top = ValueTracker(.04)
        self.add(Line(xy(-6.40,height(0)), xy(-.64,height(0)), color=INK, stroke_width=3))
        self.add(Polygon(xy(-4.99,height(0)),xy(-4.83,height(.32)),xy(-4.72,height(.17)),
                         xy(-4.55,height(.50)),xy(-4.40,height(0)),
                         color=GOLD,fill_opacity=1))
        self.add(label("z (km)", xy(.70,3.22)), label("°C", xy(5.96,-2.72)))
        self.add(Line(graph(-10,0),graph(-10,Z_MAX),color=INK,stroke_width=2),
                 Line(graph(-10,0),graph(40,0),color=INK,stroke_width=2))
        for t in range(-10,41,10):
            p = graph(t,0)
            self.add(label(str(t), p + xy(0,-.28),19))
        for z in [0,1,2,3]:
            p = graph(-10,z)
            self.add(label(str(z),p+xy(-.25,0),20))
            if z:
                self.add(Line(p,graph(40,z),color="#D2DEDF",stroke_width=1))
        self.add(label("T",xy(4.35,3.2),24,GOLD), label("Td",xy(5.42,3.2),24,BLUE))
        self.add(Line(xy(3.79,3.2),xy(4.1,3.2),color=GOLD),
                 DashedLine(xy(4.77,3.2),xy(5.16,3.2),color=BLUE,dash_length=.06))

        def profile():
            z = top.get_value()
            dry = min(z, BASE)
            lines = VGroup(Line(graph(temperature(0),0),graph(temperature(dry),dry),
                                color=GOLD,stroke_width=5),
                           DashedLine(graph(dewpoint(0),0),graph(dewpoint(dry),dry),
                                      color=BLUE,stroke_width=4,dash_length=.11))
            if z > BASE:
                lines.add(Line(graph(temperature(BASE),BASE),graph(temperature(z),z),
                               color=GREEN,stroke_width=6))
            for t, color in [(temperature(z),GOLD),(dewpoint(z),BLUE)]:
                lines.add(Dot(graph(t,z),radius=.067,color=GREEN if z>=BASE else color))
            return lines

        def plume():
            ztop = top.get_value()
            particles = VGroup()
            # Les volutes se recouvrent et s’incurvent sous le vent ambiant.
            for z in np.linspace(.02, min(ztop, BASE), 17):
                x = core(z)
                r = min(.11 + .19*z, (height(z)-height(0))/2)
                for sign in (-1,1):
                    puff = Circle(radius=r, stroke_width=0,fill_color=SMOKE,
                                  fill_opacity=.30).move_to(xy(x+sign*r*.48,height(z)-r))
                    particles.add(puff)
            if ztop > BASE:
                depth = ztop - BASE
                # Le bord inférieur du condensat suit le niveau de saturation.
                # Silhouette à base plane, trois bourgeonnements au sommet.
                shape = VMobject(color=BLUE, stroke_width=2.5,
                                 fill_color="#FAFFFF", fill_opacity=1)
                def point(x, y):
                    return xy(core(BASE) + x * depth, height(BASE + y * depth))
                shape.start_new_path(point(-.71,0))
                for controls in [
                    ((-.97,.08),(-.98,.49),(-.65,.51)),
                    ((-.65,.80),(-.43,.88),(-.24,.81)),
                    ((-.09,1.10),(.36,1.07),(.43,.76)),
                    ((.77,.84),(.93,.57),(.82,.40)),
                    ((1.10,.28),(1.04,.05),(.84,0)),
                ]:
                    shape.add_cubic_bezier_curve_to(*(point(x,y) for x,y in controls))
                shape.close_path()
                particles.add(shape)
            return particles

        self.add(always_redraw(plume),always_redraw(profile))
        self.play(top.animate.set_value(1.70),run_time=3.0,rate_func=linear)
        self.wait(1.35)
        self.play(top.animate.set_value(BASE),run_time=1.8,rate_func=linear)
        self.add(DashedLine(xy(-5.85,height(BASE)),graph(temperature(BASE),BASE),
                            dash_length=.09,color=GREEN,stroke_width=1.6))
        self.wait(.8)
        self.play(top.animate.set_value(3.40),run_time=2.6,rate_func=linear)
        self.wait(2.3)
