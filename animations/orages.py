"""Descentes d’air et précipitations. Les quatre coupes et plans sont idéalisés.
Les deux chronologies finales emploient les dates et mesures publiées dans
FR/foudre.md et FR/pluie-mouillante.md. Aucune valeur manquante n’est interpolée.
"""
from pathlib import Path
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
from matplotlib.patches import Ellipse
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/figures"
INK, WIND, ICE, FIRE, MUTED = "#203e4c", "#227793", "#c5e1e9", "#ad5125", "#697783"
RAIN = json.loads((ROOT / "assets/camp-fire/novembre-2018.json").read_text())[
    "observations"
]


def label(ax, x, y, txt, color=INK, **style):
    ax.text(x, y, txt, color=color, fontsize=11, **style)


def arrow(ax, x0, y0, x1, y1, color=WIND):
    ax.annotate(
        "",
        (x1, y1),
        (x0, y0),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=2.3, mutation_scale=15),
    )


def terrain(ax):
    ax.plot([0.3, 9.7], [0.45, 0.45], color=INK, lw=1.2)


def rainshaft(ax, x, bottom, t, wet):
    # Phase offsets represent drops at different positions within the shaft.
    for i, dx in enumerate(np.linspace(-0.75, 0.75, 9)):
        for phase in (0, 0.33, 0.67):
            depth = (t * 2 + phase + i * 0.12) % 1
            y = 3.48 - depth * (3.48 - bottom)
            ax.plot(
                [x + dx, x + dx - 0.05],
                [y, y + 0.15],
                color=WIND,
                alpha=0.72 if wet else 0.87 * (1 - depth) + 0.04,
                lw=1.6,
            )


def burst(ax, t, wet):
    terrain(ax)
    x = 4.4
    ax.add_patch(Ellipse((x, 3.55), 3.2, 0.56, color=ICE))
    if wet:
        ax.fill_between([x - 0.82, x + 0.82], 0.45, 3.48, color=ICE, alpha=0.34)
        ax.plot([x - 0.82, x + 0.82], [0.45, 0.45], color=WIND, lw=3)
    rainshaft(ax, x, 0.46 if wet else 1.48, t, wet)
    head = 3.1 - 2.57 * min(1, t / 0.66)
    arrow(ax, x, 3.29, x, head)
    extent = 3.0 * np.clip((t - 0.64) / 0.36, 0, 1)
    if extent > 0.1:
        for sign in (-1, 1):
            arrow(ax, x + sign * 0.25, 0.62, x + sign * extent, 0.62)
    label(ax, 0.45, 2.1, "Pluie au sol" if wet else "Virga")
    label(ax, 6.42, 2.44, "Noyau précipitant" if wet else "Air sec sous le nuage")
    label(
        ax,
        6.42,
        1.81,
        "La pluie subsiste\njusqu’au sol."
        if wet
        else "Les gouttes s’évaporent\npendant la chute.",
    )
    label(ax, 0.4, 0.06, "Coupe verticale · les flèches suivent l’air")


def dry(ax, t):
    burst(ax, t, False)


def wet(ax, t):
    burst(ax, t, True)


def gust_front(ax, t):
    x = 2 + 6 * t
    y = np.linspace(0.52, 3.92, 90)
    edge = x + 0.34 * np.sin((y - 0.5) * np.pi / 3.5)
    ax.fill_betweenx(y, 0.35, edge, color=ICE)
    ax.plot(edge, y, c=WIND, lw=2.3)
    ax.add_patch(Ellipse((1.05, 2.2), 1.25, 2, color=WIND, alpha=0.72))
    label(ax, 0.38, 3.97, "Noyau de pluie")
    for pos, name in [(3.3, "A"), (5.2, "B")]:
        ax.scatter(pos, 2.18, s=50, color=INK)
        label(ax, pos, 1.8, "Station " + name, ha="center")
        if pos < x + 0.34:
            arrow(ax, pos - 0.5, 2.54, pos + 0.5, 2.54)
    ax.plot([7.15, 7.28, 7.19], [1.35, 2.13, 2.98], color=FIRE, lw=5)
    label(ax, 7.56, 2, "Lisière", FIRE)
    label(ax, 0.38, 0.07, "Vue en plan · le bord bleu est le front de rafales")


def outflow(ax, t):
    for center, reaches in [(2.5, False), (7.5, True)]:
        ax.add_patch(Ellipse((center, 3.45), 3.1, 0.55, color=ICE))
        h = np.linspace(0.48, 3.25, 70)
        axis = center - 0.26 + 0.13 * h
        ax.fill_betweenx(
            h, axis - 0.10 - 0.06 * h, axis + 0.10 + 0.06 * h, color=MUTED, alpha=0.46
        )
        floor = 0.6 if reaches else 1.65
        end = 3.12 - (3.12 - floor) * min(1, t / 0.68)
        arrow(ax, center + 1.05, 3.16, center + 0.78, end)
        if reaches and t > 0.68:
            length = 1.2 * min(1, (t - 0.68) / 0.25)
            for sign in (-1, 1):
                arrow(ax, center + 0.78, 0.59, center + 0.78 + sign * length, 0.59)
    terrain(ax)
    label(ax, 2.5, 0.04, "Descente dissipée en altitude", ha="center")
    label(ax, 7.5, 0.04, "Étalement près du sol", ha="center")


def lightning(ax, t):
    # Positions on time axis in hours relative to 16:00 AEDT 7 February.
    def xpos(hours):
        return 0.6 + 0.79 * hours

    ticks = [
        (50 / 60, "16 h 50", "Premier éclair détecté\nprès du complexe"),
        (2, "18 h", "Départ attribué à la foudre\ndans le registre"),
        (10, "02 h–03 h", "Foyer secondaire visible\nau passage satellite"),
    ]
    ax.plot([0.6, 9.43], [2.0, 2.0], c=MUTED, lw=1)
    for i, (h, stamp, txt) in enumerate(ticks):
        active = 11 * t >= h
        x = xpos(h)
        side = 1 if i != 1 else -1
        color = (FIRE if i == 1 else WIND) if active else "#879397"
        ax.plot([x, x], [2, 2 + 0.53 * side], color=color)
        ax.scatter(x, 2, s=70, facecolor=color if active else "white", edgecolor=color)
        label(ax, x, 2 + 0.75 * side, stamp, color, weight="bold", ha="center")
        label(ax, x, 3.22 if side > 0 else 0.44, txt, color, ha="center")
    cursor = xpos(t * 11)
    ax.plot([cursor, cursor], [1.85, 2.15], color=INK, lw=3)
    ax.axvline(xpos(8), ymin=0.28, ymax=0.58, ls=":", color=MUTED)
    label(ax, xpos(8), 0.88, "Minuit", MUTED, ha="center")


def rain(ax, t):
    ax.axis("off")
    for (bottom, height, field, top, color, title) in [
        (
            0.55,
            0.33,
            "extension_ha",
            1400,
            FIRE,
            "Extension journalière cartographiée (ha)",
        ),
        (0.06, 0.32, "oroville", 28, WIND, "Pluie à Oroville (mm par jour de relevé)"),
    ]:
        plot = ax.inset_axes([0.09, bottom, 0.86, height])
        plot.set(xlim=(15.4, 25.6), ylim=(0, top), xticks=range(16, 26))
        plot.set_title(title, loc="left", fontsize=10, color=INK)
        plot.spines[["top", "right"]].set_visible(False)
        plot.tick_params(labelsize=8, length=2)
        for row in RAIN:
            day = row["jour"]
            if day > 16 + 9 * t + 1e-6:
                continue
            val = row[field]
            if val is None:
                plot.scatter(day, 0.08 * top, c=MUTED, marker="x", s=19)
            elif val == 0:
                plot.plot(day, 0, marker="_", ms=9, color=color, clip_on=False)
            else:
                plot.bar(day, val, color=color, width=0.62)
        if field == "extension_ha":
            plot.set_xticklabels([])
        else:
            plot.set_xlabel("Novembre 2018", fontsize=9, labelpad=1)


SCENES = [
    (
        "virga",
        "Une rafale sous un rideau de virga",
        "Une couche sèche sépare la base du nuage et la lisière.",
        dry,
    ),
    (
        "microburst-humide",
        "La pluie accompagne la descendance",
        "Le rideau de pluie et l’air qui s’étale ont des emprises différentes.",
        wet,
    ),
    (
        "front-rafales",
        "Un front de rafales atteint deux stations puis le feu",
        "Suivre le bord de l’air refroidi depuis l’orage extérieur.",
        gust_front,
    ),
    (
        "sortie-pyroconvective",
        "La descendance atteint-elle le sol ?",
        "Deux évolutions possibles sur le bord d’une colonne alimentée par le feu.",
        outflow,
    ),
    (
        "foudre",
        "Du premier éclair au foyer détecté",
        "Victoria · 7 au 8 février 2009 · heures locales (UTC + 11)",
        lightning,
    ),
    (
        "pluie-mouillante",
        "Camp Fire · la pluie et les derniers contours",
        "Du 16 au 25 novembre · × donnée absente, trait au niveau zéro = 0 mm mesuré",
        rain,
    ),
]


def render(scenes=SCENES):
    OUT.mkdir(exist_ok=True, parents=True)
    for name, title, caption, scene in scenes:
        fig, ax = plt.subplots(figsize=(9, 4.7))
        fig.subplots_adjust(left=0.055, right=0.95, top=0.76, bottom=0.15)
        fig.text(0.055, 0.90, title, color=INK, fontsize=18, weight="bold")
        fig.text(0.055, 0.815, caption, color=INK, fontsize=11)
        foot = {
            "foudre": "Chronologie publiée · Dowdy et al. (2017), fig. 5 et registre du Victoria",
            "pluie-mouillante": "Données · NIST TN 2135, tableau 37 · NOAA GHCN-D, Oroville Municipal Airport",
        }
        fig.text(
            0.055,
            0.04,
            foot.get(name, "Schéma de principe · temps et distances illustratifs"),
            color=INK,
            fontsize=9,
        )

        def frame(t):
            ax.clear()
            ax.set(xlim=(0, 10), ylim=(-0.12, 4.28))
            ax.axis("off")
            scene(ax, t)

        writer = FFMpegWriter(
            fps=8,
            codec="libx264",
            extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
        )
        with writer.saving(fig, OUT / f"{name}.mp4", dpi=120):
            for t in np.linspace(0, 1, 65):
                frame(t)
                writer.grab_frame()
        frame(1.0)
        fig.savefig(OUT / f"{name}.png", dpi=120)
        plt.close(fig)


if __name__ == "__main__":
    render()
