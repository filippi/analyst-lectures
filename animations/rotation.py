"""Schémas cinématiques idéalisés, sans ajustement aux incendies des fiches."""
import numpy as np
from matplotlib.patches import Ellipse
from orages import FIRE, INK, WIND, ICE, MUTED, arrow, label, render, terrain


def vortex(ax, t):
    x, y = np.meshgrid(np.linspace(1, 6, 90), np.linspace(0.25, 3.95, 70))
    dx, dy = x - 3.6, y - 2.1
    # Rotation amortie, projetée sur la direction radar -> pixel.
    amplitude = (0.12 + 0.88 * t) * np.exp(-(dx**2 + dy**2))
    radial = amplitude * (-dy * x + dx * (y - 2.1)) / np.hypot(x, y - 2.1)
    ax.contourf(
        x, y, radial, levels=np.linspace(-0.5, 0.5, 23), cmap="RdBu_r", extend="both"
    )
    ax.plot(3.6, 2.1, "+", color=INK)
    label(ax, 0.1, 2.08, "Radar", ha="left")
    label(ax, 6.3, 2.7, "Bleu · vers le radar", WIND)
    label(ax, 6.3, 2.05, "Rouge · s’en éloigne", FIRE)
    label(ax, 6.3, 1.15, "+  axe imposé")
    label(ax, 1, -0.02, "Vue en plan · vitesse radiale relative")


def rolls(ax, t):
    terrain(ax)
    for cx, sign in ((3.5, 1), (6.5, -1)):
        phase = np.linspace(0, 2 * np.pi, 151)
        ax.plot(cx + 1.35 * np.cos(phase), 2 + np.sin(phase), color=WIND)
        for start in (0, 2.1, 4.2):
            a = start + sign * t * 4
            b = a + sign * 0.28
            arrow(
                ax,
                cx + 1.35 * np.cos(a),
                2 + np.sin(a),
                cx + 1.35 * np.cos(b),
                2 + np.sin(b),
            )
    label(ax, 5, 3.55, "Ascendance commune", ha="center")
    label(ax, 5, 0.03, "Coupe perpendiculaire au vent moyen", ha="center")


def brands(ax, t):
    terrain(ax)
    for end, top, color in ((4.7, 1.6, FIRE), (8.5, 3.35, WIND)):
        s = np.linspace(0, t, 80)
        x, y = 1 + (end - 1) * s, 0.46 + top * 4 * s * (1 - s)
        ax.plot(x, y, color=color, lw=2)
        ax.scatter(x[-1], y[-1], c=color, s=52)
    label(ax, 0.95, 0.04, "Émission")
    label(ax, 5.6, 3.5, "Transport par le vent")
    label(ax, 5.4, 0.85, "Dépôt possible", FIRE)


def spots(ax, t):
    ax.fill_betweenx([0.55, 3.55], 0.5, 1.4 + t, color=FIRE, alpha=0.65)
    for i, (x, y) in enumerate(
        ((3.1, 2.45), (4.15, 2.05), (5.0, 2.55), (5.35, 1.45), (6.35, 2.3))
    ):
        age = t - i * 0.085 - 0.12
        if age >= 0:
            ax.add_patch(
                Ellipse(
                    (x + age * 0.6, y),
                    0.10 + age * 2.7,
                    0.10 + age * 1.65,
                    facecolor="#c47043",
                    edgecolor="none",
                )
            )
    label(ax, 0.55, 0.08, "Feu principal")
    label(ax, 3.7, 3.65, "Allumages successifs en avant")
    arrow(ax, 7.65, 1.8, 9.2, 1.8)
    label(ax, 7.72, 2.15, "Vent")


def junction(ax, t):
    x = np.linspace(1, 6 - 2.7 * t, 80)
    for sign in (-1, 1):
        ax.plot([1, 6], [2 + sign * 1.7, 2], ls="--", color=MUTED)
        ax.plot(x, 2 + sign * 0.34 * (x.max() - x), color=FIRE, lw=3)
    ax.scatter(x.max(), 2, color=INK, s=55)
    arrow(ax, 6, 1.68, 3.3, 1.68)
    label(ax, 6.55, 2.5, "Point de jonction")
    label(ax, 6.55, 1.85, "Tirets · fronts initiaux")
    label(ax, 0.7, 0.06, "Vue en plan · vitesse normale de chaque branche constante")


def shade(ax, t):
    terrain(ax)
    for cx, factor, txt in ((2.65, 1.0, "Ciel clair"), (7.2, 0.40, "Sous les fumées")):
        h = 0.65 + (1.35 + t * 1.3) * factor
        ax.fill_between([cx - 1.6, cx + 1.6], 0.46, h, color=ICE)
        ax.plot([cx - 1.6, cx + 1.6], [h, h], ls="--", color=WIND)
        if factor < 1:
            ax.add_patch(Ellipse((cx, 3.05), 3.35, 0.50, color=MUTED, alpha=0.7))
        for dx in (-0.6, 0.6):
            arrow(
                ax,
                cx + dx,
                2.76 if factor < 1 else 3.55,
                cx + dx,
                2.76 - 1.95 * factor if factor < 1 else 1.6,
                FIRE,
            )
        label(ax, cx, 3.83, txt, ha="center")
    label(
        ax,
        5,
        0.02,
        "Coupe de jour · hauteur de la couche mélangée en tirets",
        ha="center",
    )


SCENES = [
    (
        "vortex-feu",
        "Le couplet Doppler d’un vortex",
        "Un même balayage échantillonne les deux flancs d’une rotation.",
        vortex,
    ),
    (
        "rouleaux-feu",
        "Deux rouleaux le long des flancs",
        "Les marqueurs suivent l’air en coupe transversale.",
        rolls,
    ),
    (
        "brandons",
        "Deux trajectoires de brandons",
        "Une injection plus haute et un séjour plus long peuvent déporter le dépôt.",
        brands,
    ),
    (
        "sautes-multiples",
        "Des foyers séparés au front commun",
        "La réunion des foyers fait avancer le contour extérieur par bonds.",
        spots,
    ),
    (
        "jonction-fronts",
        "Suivre la pointe et les deux branches",
        "La pointe du V se déplace même à vitesse normale constante.",
        junction,
    ),
    (
        "ombrage-fumees",
        "Le mélange diurne sous les fumées",
        "À forçage identique, la fumée atténue le rayonnement solaire au sol.",
        shade,
    ),
]

if __name__ == "__main__":
    render(SCENES)
