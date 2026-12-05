"""Animations du groupe Relief. Les cinq mécanismes sont schématiques.

La carte supplémentaire de Freixo utilise le polygone ICNF 29832 (2003) et
les centres THERRA v1 du 5 au 7 août inclus qui se trouvent dans ce polygone.
Sources et identifiants sont indiqués dans FR/ravin.md.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/figures"
INK, BLUE, FIRE = "#263f4c", "#216e91", "#a14f21"
TERRAIN, EARTH, AIR = "#ebe4d4", "#85755d", "#dceef2"


def canvas(ax):
    ax.set(xlim=(0, 10), ylim=(0, 4))
    ax.axis("off")


def arrow(ax, x, y, dx, dy, color=BLUE):
    ax.annotate(
        "",
        (x + dx, y + dy),
        (x, y),
        arrowprops={
            "arrowstyle": "-|>",
            "mutation_scale": 14,
            "lw": 1.8,
            "color": color,
        },
    )


def label(ax, x, y, words, color=INK, **options):
    ax.text(x, y, words, color=color, fontsize=11, **options)


def valley(x):
    return 1.32 + 0.115 * x + 0.45 * np.tanh(x - 5)


def col(ax, phase):
    canvas(ax)
    x = np.linspace(0, 10, 300)
    width = 1.05 - 0.47 * np.exp(-(((x - 5) / 1.8) ** 2))
    for side in (-1, 1):
        bank = valley(x) + side * width
        ax.fill_between(x, bank, 4 if side > 0 else 0, color=TERRAIN)
        for offset in (0, 0.23, 0.48):
            ax.plot(x, bank + side * offset, color=EARTH, alpha=0.5, lw=0.9)
    label(ax, 0.3, 3.55, "Vent au-dessus des crêtes")
    arrow(ax, 4.4, 3.61, -1.15, 0)
    for offset in (0.0, 0.27, 0.54, 0.81):
        a = 9.6 - 9 * ((phase + offset) % 1)
        arrow(ax, a, valley(a), -0.52, valley(a - 0.52) - valley(a))
    for pos, name in [(2.1, "Sortie"), (5.0, "Passage"), (8.15, "Entrée")]:
        ax.scatter(pos, valley(pos) - 0.37, color=INK, s=22)
        label(ax, pos, valley(pos) - 0.65, name, ha="center")
    label(ax, 9.55, 3.6, "N ↑", ha="right")


def hill(x):
    return 0.22 + 1.53 * np.exp(-(((x - 3.6) / 1.75) ** 2))


def foehn(ax, phase):
    canvas(ax)
    x = np.linspace(0, 10, 300)
    wave = 0.59 * np.sin((x - 4.1) * 1.95) * np.exp(-0.32 * np.maximum(x - 4.1, 0))

    def path(line):
        return hill(x) + 0.36 + line * 0.52 + np.where(x > 4.1, wave * 0.65, 0)

    ax.fill_between(x, 0, hill(x), color=TERRAIN)
    ax.plot(x, hill(x), c=EARTH)
    for j in range(3):
        curve = path(j)
        ax.plot(x, curve, color=BLUE, lw=1.2, alpha=0.6)
        for start in (0.05, 0.43, 0.76):
            pos = (phase + start) % 1 * 9.5
            arrow(
                ax,
                pos,
                np.interp(pos, x, curve),
                0.33,
                np.interp(pos + 0.33, x, curve) - np.interp(pos, x, curve),
            )
    label(ax, 0.1, 0.17, "Amont")
    label(ax, 4.5, 0.15, "Versant sous le vent")
    label(ax, 6.95, 2.75, "Onde sous le vent", ha="center")
    label(ax, 3.7, 3.6, "Crête", ha="center")


def ressaut(ax, phase):
    canvas(ax)
    x = np.linspace(0, 10, 310)
    ground = 0.23 + 1.45 / (1 + np.exp(2 * (x - 2.2)))
    pos = 5.85 + 0.75 * np.sin(2 * np.pi * phase)
    logistic = 1 / (1 + np.exp(-5 * (x - pos)))
    top = ground + 0.5 + 1.28 * logistic
    ax.fill_between(x, ground, top, color=AIR)
    ax.fill_between(x, 0, ground, color=TERRAIN)
    ax.plot(x, ground, color=EARTH)
    ax.plot(x, top, color=BLUE, lw=2)
    arrow(ax, 3.25, 0.65, 1.38, -0.10)
    arrow(ax, 7.7, 0.82, 0.56, 0)
    ax.axvline(pos, ymin=0.16, ymax=0.71, color=BLUE, ls=":", lw=1.2)
    label(ax, pos, 3.05, "Ressaut", ha="center")
    ax.scatter(5.85, 0.26, marker="^", s=75, color=FIRE)
    label(ax, 5.85, 0.03, "Lisière", ha="center", color=FIRE)
    label(ax, 0.12, 2.7, "Couche mince")
    label(ax, 7.25, 2.34, "Couche épaissie")


def lateral(ax, phase):
    canvas(ax)
    x = np.linspace(0, 10, 260)
    for offset in (-1.25, -0.85, -0.46, 0, 0.46, 0.85, 1.25):
        line = 2.78 + 0.09 * np.sin(x * 0.8) - abs(offset) * 0.12 + offset
        ax.plot(
            x,
            line,
            color=EARTH,
            lw=2.4 if offset == 0 else 0.7,
            alpha=0.9 if offset == 0 else 0.4,
        )
    label(ax, 7.9, 2.92, "Crête")
    arrow(ax, 0.68, 3.8, 0, -0.98)
    label(ax, 0.95, 3.55, "Vent général")
    t = np.linspace(0, 2 * np.pi, 160)
    reach = 1.0 + 4.0 * phase
    ax.fill(
        1.9 + reach / 2 + (reach / 2) * np.cos(t),
        2 + 0.28 * np.sin(t),
        color="#efd6b6",
        ec=FIRE,
        lw=2,
    )
    label(ax, 2, 1.08, "Extension le long de la crête", color=FIRE)
    for xspot, when in [(4.6, 0.38), (5.4, 0.57), (6.35, 0.8)]:
        if phase >= when:
            ax.scatter(xspot, 2.1, s=17 + 55 * (phase - when), color=FIRE)
    label(ax, 7.6, 0.35, "Versant sous le vent", ha="center")


def ravin(ax, phase):
    canvas(ax)
    # Vue en plan. Les courbes en V pointent vers le haut du talweg.
    grid = np.linspace(0.2, 9.8, 240)
    for high in np.arange(0.5, 5.2, 0.5):
        h = high - 0.29 * np.abs(grid - 5)
        ax.plot(grid, h, color=EARTH, alpha=0.48, lw=1)
    ax.plot([5, 5], [0.22, 3.8], color=BLUE, ls="--", alpha=0.55)
    ax.annotate("Amont", (5, 3.91), ha="center", color=INK, backgroundcolor="white")
    label(ax, 0.15, 0.12, "Aval")

    def front(t, current=False):
        altitude = 0.4 + 2.9 * (0.12 * t + 0.88 * t * t)
        half = 0.38 + 0.82 * t
        xs = np.linspace(-half, half, 50)
        ax.plot(
            5 + xs,
            altitude - 0.17 * (xs / half) ** 2,
            color=FIRE,
            alpha=1 if current else 0.52,
            lw=3 if current else 1.3,
        )

    for step in (0, 0.25, 0.5, 0.75, 1):
        if step <= phase:
            front(step)
    front(phase, True)
    label(ax, 0.3, 3.43, "Positions à intervalles\nde temps égaux", color=FIRE)


SCENES = [
    (
        "col",
        "Quand le vent s’aligne sur le passage",
        "Vue en plan · comparer le sens des flèches en vallée et en altitude",
        col,
    ),
    (
        "foehn",
        "De la crête au versant sous le vent",
        "Coupe verticale · suivre l’air à travers une onde stationnaire",
        foehn,
    ),
    (
        "ressaut",
        "Où le courant ralentit-il et s’épaissit-il ?",
        "Coupe verticale · le déplacement du ressaut change le régime à la lisière",
        ressaut,
    ),
    (
        "lateral",
        "Un feu peut s’étendre en travers du vent",
        "Vue en plan · repérer les foyers isolés avant qu’ils rejoignent la lisière",
        lateral,
    ),
    (
        "ravin",
        "Une lisière accélère en remontant un ravin",
        "Vue en plan · les courbes de niveau dessinent le creux du talweg",
        ravin,
    ),
]


def freixo_map():
    src = ROOT / "assets/freixo"
    feature = json.loads((src / "icnf-29832.geojson").read_text())
    points = json.loads((src / "detections.json").read_text())
    fig, ax = plt.subplots(figsize=(8, 5))
    for ring in feature["geometry"]["coordinates"]:
        lon, lat = np.array(ring).T
        ax.plot(lon, lat, color=EARTH, lw=1.2)
    for day, marker, color in [(5, "o", FIRE), (6, "^", BLUE), (7, "s", "#297366")]:
        active = [p for p in points if int(p["utc"][8:10]) == day]
        ax.scatter(
            [p["longitude"] for p in active],
            [p["latitude"] for p in active],
            marker=marker,
            color=color,
            s=44,
            label=f"{day} août",
            zorder=3,
        )
    ax.set_aspect(1 / np.cos(np.deg2rad(41.13)))
    ax.ticklabel_format(useOffset=False)
    ax.set(xlabel="Longitude (°)", ylabel="Latitude (°)")
    ax.set_title(
        "Freixo de Espada à Cinta · août 2003", loc="left", weight="bold", color=INK
    )
    ax.legend(loc="upper right", frameon=False)
    ax.grid(alpha=0.18)
    fig.subplots_adjust(left=0.12, bottom=0.22, right=0.96)
    fig.text(
        0.10,
        0.055,
        "Contour annuel ICNF 29832  ·  Centres de pixels THERRA v1, clé A5I2XYA_L7Y",
        color=INK,
        fontsize=9,
    )
    fig.savefig(OUT / "freixo.png", dpi=140)
    plt.close(fig)


def render():
    OUT.mkdir(exist_ok=True, parents=True)
    for name, title, caption, scene in SCENES:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        fig.subplots_adjust(left=0.06, right=0.95, top=0.75, bottom=0.17)
        fig.text(0.06, 0.9, title, color=INK, fontsize=18, weight="bold")
        fig.text(0.06, 0.805, caption, color=INK, fontsize=11)
        fig.text(
            0.06,
            0.06,
            "Schéma de principe · géométrie et temps illustratifs",
            color=INK,
            fontsize=9,
        )
        writer = FFMpegWriter(
            fps=6,
            codec="libx264",
            extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
        )
        with writer.saving(fig, OUT / f"{name}.mp4", dpi=120):
            for i, phase in enumerate(np.linspace(0, 1, 49)):
                ax.clear()
                scene(ax, phase)
                writer.grab_frame()
                if i == 42:
                    fig.savefig(OUT / f"{name}.png", dpi=120)
        plt.close(fig)
    freixo_map()


if __name__ == "__main__":
    render()
