"""Schémas pédagogiques de convection. Les trajectoires, durées et dimensions
sont illustratives. Les mesures de terrain figurent dans les fiches françaises.
Le pyroCu utilise la scène Manim existante (panache_pyrocu.py).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
from matplotlib.patches import Ellipse
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "assets" / "figures"
INK, WIND, HEAT, CLOUD, SMOKE = "#233e4b", "#207792", "#bb612a", "#9acbd7", "#747c85"


def point(ax, x, y, label, color=INK):
    ax.scatter(x, y, s=35, c=color, edgecolor="white", zorder=5)
    ax.annotate(
        label,
        (x, y),
        xytext=(0, 9),
        textcoords="offset points",
        ha="center",
        color=color,
        fontsize=11,
        weight="bold",
        bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1),
    )


def inflow(ax, t):
    x, y = np.meshgrid(np.linspace(-4, 4, 15), np.linspace(-1.9, 1.9, 9))
    strength = np.clip((t - 0.18) / 0.56, 0, 1)
    weight = strength * np.exp(-0.2 * x**2 - 0.55 * y**2)
    u, v = 0.56 - 2.0 * x * weight, -1.65 * y * weight
    ax.quiver(
        x,
        y,
        u,
        v,
        color=WIND,
        angles="xy",
        scale_units="xy",
        scale=3.1,
        width=0.0038,
        pivot="mid",
    )
    ax.plot([0, 0], [-0.65, 0.65], lw=6, c=HEAT, alpha=0.25 + 0.75 * strength)
    point(ax, -1.45, 0, "A")
    point(ax, 1.45, 0, "B")
    point(ax, -3.55, 1.7, "Témoin")
    ax.text(
        -4.3,
        -2.35,
        "Vent ambiant →" if t < 0.2 else "A → front ← B",
        color=INK,
        fontsize=13,
    )
    ax.set(xlim=(-4.4, 4.4), ylim=(-2.6, 2.55), aspect="equal")
    ax.axis("off")


def reach(time):
    # Three pulses of unequal duration reaching towards the same fuel element.
    return 0.8 + sum(
        a * np.exp(-(((time - c) / width) ** 2))
        for a, c, width in [(2.25, 0.2, 0.085), (2.65, 0.52, 0.12), (2.1, 0.82, 0.075)]
    )


def flame(ax, t):
    s = np.linspace(0, 1, 150)
    tip = reach(t)
    upper = 0.14 + 1.65 * (1 - s) + 0.28 * np.sin(s * np.pi * 3) * (1 - s)
    lower = 0.14 - 0.20 * (1 - s) * s
    ax.fill_between(s * tip, lower, upper, color=HEAT)
    ax.plot([-0.2, 3.8], [0, 0], color=INK)
    point(ax, 2.55, 0.16, "Repère fixe")
    times = np.linspace(0, 1, 360)
    ax.plot(4.5 + 3.8 * times, 0.25 + 0.47 * reach(times), color=SMOKE, alpha=0.45)
    ax.plot([4.5, 8.3], [0.25 + 0.47 * 2.55] * 2, ls="--", color=INK)
    ax.scatter(4.5 + 3.8 * t, 0.25 + 0.47 * tip, c=HEAT, s=65, zorder=4)
    ax.text(4.52, 2.15, "Portée de la flamme", color=INK, fontsize=12)
    ax.text(4.52, 0.05, "Temps →", color=INK)
    ax.text(0.05, 2.15, "Coupe le long du vent", color=INK, fontsize=12)
    ax.set(xlim=(-0.5, 8.6), ylim=(-0.22, 2.55))
    ax.axis("off")


def dry(ax, t):
    z = np.linspace(0, 1, 160)
    center = 1.35 + 2.1 * z**1.5
    width = 0.12 + 0.64 * z
    ax.fill_betweenx(3.2 * z, center - width, center + width, color=SMOKE, alpha=0.2)
    for lag in (0, 0.28, 0.56, 0.84):
        height = 1 - (1 - (t + lag) % 1) ** 1.5
        ax.add_patch(
            Ellipse(
                (1.35 + 2.1 * height**1.5, 3.2 * height),
                0.25 + 0.95 * height,
                0.18 + 0.42 * height,
                color=SMOKE,
                alpha=0.6 * (1 - 0.65 * height),
            )
        )
    for h in (0.3, 0.64):
        axis = 1.35 + 2.1 * h**1.5
        ax.annotate(
            "",
            (axis + 0.25, h * 3.2 + 0.07),
            (axis + 1.55, h * 3.2 - 0.15),
            arrowprops=dict(arrowstyle="-|>", color=WIND, lw=2),
        )
    ax.text(4.15, 1.27, "Air incorporé", color=WIND)
    ax.axhline(3.25, color=WIND, ls=":")
    ax.text(0.12, 3.37, "Couche stable", color=WIND)
    ax.plot([1.13, 1.57], [0.02, 0.02], color=HEAT, lw=6)
    ax.set(xlim=(0, 6), ylim=(-0.12, 3.74), aspect="equal")
    ax.axis("off")


def deep(ax, t):
    # Normalized heights above source, no pressure or temperature retrieval.
    top = 0.21 + 0.77 * t
    base, ice = 0.31, 0.66
    z = np.linspace(0, top, 180)
    axis = 1.5 + 0.55 * z
    width = 0.075 + 0.20 * z + 0.64 * np.maximum(0, (z - 0.77) / 0.22) ** 2
    for low, high, color in [(0, base, SMOKE), (base, ice, CLOUD), (ice, 1, WIND)]:
        mask = (z >= low) & (z <= high)
        ax.fill_betweenx(
            z[mask], (axis - width)[mask], (axis + width)[mask], color=color
        )
    for h, name in [(base, "Base du nuage"), (ice, "Couche de phase mixte")]:
        ax.axhline(h, ls=":", lw=1.2, color=INK)
        ax.text(0.05, h + 0.025, name, fontsize=10, color=INK)
    ax.plot([axis[-1] + width[-1], 3.16], [top, top], c=HEAT)
    ax.text(3.19, top, "Sommet", va="center", fontsize=11, color=HEAT)
    ax.set(xlim=(0, 4), ylim=(-0.01, 1.04))
    ax.axis("off")


def merger(ax, t):
    z = np.linspace(0, 1, 160)
    gap = 1.48 - 1.24 * t
    for sign in (-1, 1):
        center = 3 + sign * gap * np.exp(-2.2 * z)
        width = 0.13 + 0.46 * z
        ax.fill_betweenx(
            z * 2.8, center - width, center + width, color=SMOKE, alpha=0.39
        )
        ax.plot(
            [3 + sign * gap - 0.16, 3 + sign * gap + 0.16], [0, 0], color=HEAT, lw=6
        )
    ax.plot([0.6, 5.4], [-0.06, -0.06], color=INK)
    ax.text(3, -0.26, "Deux sources actives au sol", ha="center", color=HEAT)
    ax.text(0.1, 3.12, "Coupe entre les foyers", color=INK)
    ax.set(xlim=(0, 6), ylim=(-0.45, 3.45), aspect="equal")
    ax.axis("off")


SCENES = [
    (
        "appel-air",
        "Le vent de part et d’autre du front",
        "Vue en plan · suivre A, B et la station témoin",
        inflow,
        0.9,
    ),
    (
        "pulsations",
        "Une flamme atteint le même repère par bouffées",
        "Le trait pointillé indique la distance du repère à la base de la flamme.",
        flame,
        0.52,
    ),
    (
        "panache-sec",
        "Une bouffée monte, s’élargit et se déporte",
        "Les flèches bleues figurent l’entraînement de l’air ambiant.",
        dry,
        0.6,
    ),
    (
        "pyrocb",
        "De la base nuageuse au sommet glacé",
        "Un scénario de croissance profonde · suivre le sommet dans la coupe",
        deep,
        1.0,
    ),
    (
        "fusion-colonnes",
        "À quelle hauteur les colonnes se rejoignent-elles ?",
        "Comparer la séparation au sol et le rapprochement des panaches en altitude.",
        merger,
        0.72,
    ),
]


def el_portal():
    """Lecture de la figure 5 de Lareau et Clements (2017), valeurs publiées."""
    fig, ax = plt.subplots(figsize=(9, 3.8))
    fig.subplots_adjust(left=0.06, right=0.95, top=0.73, bottom=0.19)
    fig.text(
        0.055,
        0.88,
        "El Portal · Le vent mesuré à la base du panache",
        fontsize=17,
        weight="bold",
        color=INK,
    )
    fig.text(
        0.055,
        0.77,
        "28 juillet 2014 · lecture d’une coupe Doppler à faible élévation",
        fontsize=11,
        color=INK,
    )
    ax.plot([0.55, 9.3], [0.58, 0.58], color="#999999", lw=1, ls=":")
    ax.scatter(0.55, 0.58, marker="D", s=65, color=INK)
    ax.text(0.55, 0.29, "Lidar", ha="center", color=INK)
    ax.fill_between([5.43, 5.67], [0.42, 0.42], [0.79, 0.79], color=HEAT)
    ax.text(5.55, 0.22, "Base du panache", ha="center", color=HEAT)
    for start, end, label, speed in [
        (2.4, 4.25, "A · côté proche", "Faible éloignement"),
        (8.75, 6.85, "B · côté éloigné", "2 à 3 m/s vers le lidar"),
    ]:
        ax.annotate(
            "",
            (end, 0.65),
            (start, 0.65),
            arrowprops=dict(arrowstyle="-|>", lw=3, color=WIND, mutation_scale=17),
        )
        mid = (start + end) / 2
        ax.text(mid, 1.19, label, ha="center", fontsize=12, weight="bold", color=INK)
        ax.text(mid, 0.91, speed, ha="center", color=WIND)
    ax.set(xlim=(0, 10), ylim=(0, 1.55))
    ax.axis("off")
    fig.text(
        0.055,
        0.075,
        "D’après Lareau et Clements (2017), fig. 5 · positions schématiques, flèches de sens uniquement.",
        fontsize=9,
        color=INK,
    )
    fig.savefig(OUT / "el-portal-convergence.png", dpi=140)
    plt.close(fig)


def render():
    OUT.mkdir(parents=True, exist_ok=True)
    el_portal()
    for slug, title, caption, draw, still in SCENES:
        fig, ax = plt.subplots(figsize=(9, 4.8))
        fig.subplots_adjust(left=0.06, right=0.95, top=0.77, bottom=0.14)
        fig.text(0.055, 0.9, title, fontsize=17, weight="bold", color=INK)
        fig.text(0.055, 0.815, caption, fontsize=11, color=INK)
        fig.text(
            0.055,
            0.055,
            "Schéma de principe · temps et distances illustratifs",
            fontsize=9,
            color=INK,
        )
        writer = FFMpegWriter(
            fps=8,
            codec="libx264",
            extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
        )
        with writer.saving(fig, OUT / f"{slug}.mp4", dpi=120):
            for phase in np.linspace(0, 1, 65):
                ax.clear()
                draw(ax, phase)
                writer.grab_frame()
        ax.clear()
        draw(ax, still)
        fig.savefig(OUT / f"{slug}.png", dpi=120)
        plt.close(fig)


if __name__ == "__main__":
    render()
