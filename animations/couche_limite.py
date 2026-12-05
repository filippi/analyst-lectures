"""Cinq schémas de mécanismes. Les profils et trajectoires sont idéalisés.

Les observations de terrain et les citations correspondantes figurent dans
chaque fiche française. Aucun profil tracé ici n'est une mesure de terrain.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "assets" / "figures"
INK, BLUE, GOLD, GREEN = "#294553", "#196885", "#9d641f", "#187469"
PALE, COOL = "#f3e5c7", "#d9ecf2"


def arrow(ax, x, y, dx, dy, color):
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2, mutation_scale=16))


def section(ax):
    ax.set(xlim=(0, 10), ylim=(-.12, 3.2))
    ax.axis("off")
    ax.axhline(0, color=INK, lw=2)


def rafales(ax, phase):
    section(ax)
    top = .48 + 1.65 * min(phase * 2, 1)
    ax.axhspan(0, top, color=COOL)
    ax.axhspan(1.9, 2.8, color=PALE, alpha=.7)
    ax.axhline(top, color=BLUE, ls="--")
    ax.text(.15, top + .04, "Sommet de la couche brassée", color=BLUE)
    ax.text(.2, 2.88, "Air plus rapide et plus sec en altitude", color=GOLD)
    for x in (4.4, 6.6, 8.4):
        arrow(ax, x, 2.5, 1.15, 0, GOLD)
    for x in (2, 4):
        arrow(ax, x, .1, .24, top * .72, BLUE)
    burst = np.sin(np.pi * np.clip(2 * phase - 1, 0, 1))
    if phase >= .5:
        arrow(ax, 6.2, 1.97, 1.25, -(.9 + .95 * burst), GOLD)
    arrow(ax, 7.7, .16, .45 + 1.35 * burst, 0, INK)
    ax.text(7.7, -.1, "Vent près du sol", va="top", color=INK)


def jet(ax, phase):
    z = np.linspace(0, 900, 181)
    background = 3 + 4 * (1 - np.exp(-z / 250))
    jet_strength = np.sin(np.pi * phase) ** 2
    speed = background + 11 * jet_strength * np.exp(-((z - 275) / 105) ** 2)
    ax.plot(background, z, ls="--", color="#788b94", label="Profil initial")
    ax.plot(speed, z, lw=3, color=BLUE, label="Profil à cet instant")
    ax.set(xlim=(0, 21), ylim=(0, 900), xlabel="Vitesse du vent (m/s)",
           ylabel="Hauteur au-dessus du sol (m)")
    if jet_strength > .13:
        index = np.argmax(speed)
        ax.scatter(speed[index], z[index], color=GOLD, s=45, zorder=4)
        ax.annotate("Nez du jet", (speed[index], z[index]), xytext=(5, 12),
                    textcoords="offset points", color=GOLD)
    ax.legend(loc="upper right", frameon=False)
    ax.grid(alpha=.18)


def rouleaux(ax, phase):
    section(ax)
    ax.axhspan(0, 2.75, color="#f4f4e8")
    ax.axhline(2.75, color=BLUE, ls="--")
    ax.text(.1, 2.85, "Sommet de la couche mélangée", color=INK)
    theta = np.linspace(0, 2 * np.pi, 160)
    for i, center in enumerate((1.65, 4.95, 8.25)):
        sign = (-1) ** i
        ax.plot(center + 1.58 * np.cos(theta), 1.38 + 1.2 * np.sin(theta),
                color="#a6baba", lw=1.5)
        for offset in (0, 2.1, 4.2):
            angle = sign * 2 * np.pi * phase + offset
            x, y = center + 1.58 * np.cos(angle), 1.38 + 1.2 * np.sin(angle)
            arrow(ax, x, y, -.26 * sign * np.sin(angle), .22 * sign * np.cos(angle), BLUE)
    ax.text(3.3, .04, "Ascendance", ha="center", color=GREEN)
    ax.text(6.6, .04, "Descendance", ha="center", color=GOLD)


def inversion(ax, phase):
    z = np.linspace(0, 1000, 201)
    # Couche froide de surface comblée progressivement par le chauffage.
    initial = 23 - .006 * z - 10 * np.maximum(1 - z / 380, 0)
    mixed = 24.44 - .0098 * z
    temp = initial + phase * np.maximum(mixed - initial, 0)
    ax.plot(initial, z, ls="--", color="#748995", label="Fin de nuit")
    ax.plot(temp, z, lw=3, color=GOLD, label="Profil en évolution")
    ax.set(xlim=(11, 26), ylim=(0, 1000), xlabel="Température (°C)",
           ylabel="Hauteur au-dessus du sol (m)")
    ax.legend(loc="upper left", frameon=False)
    ax.grid(alpha=.18)


def brise(ax, phase):
    section(ax)
    edge = 2.4 + 5.2 * phase
    ax.axhspan(0, 3.1, color="#fcf5e5")
    x = np.linspace(0, edge, 100)
    ax.fill_between(x, 0, np.minimum(.9, 1.3 * np.sqrt(edge - x)), color="#bbdfea")
    ax.axvspan(0, 2.15, ymin=0, ymax=.05, color=BLUE)
    ax.text(.1, -.09, "Mer", va="top", color=BLUE)
    ax.text(8.9, -.09, "Terre", va="top", color=INK)
    ax.text(edge - .1, 1.75, "Rencontre des flux", ha="center", color=INK)
    arrow(ax, edge-.12, .58, .08, 1.03, GREEN)
    arrow(ax, edge-1.6, .33, 1.05, 0, BLUE)
    arrow(ax, edge+1.6, .33, -1.05, 0, GOLD)
    ax.plot(5.1, .08, marker="^", ms=8, color=INK)
    ax.text(5.1, -.09, "Station", ha="center", va="top", color=INK)


SCENES = [
    ("rafales", "Une bouffée de vent atteint le sol", "Coupe verticale · croissance du mélange puis échange turbulent", rafales),
    ("jet", "Un maximum de vent au-dessus du sol", "Profil illustratif · le vent de surface reste voisin de 3 m/s", jet),
    ("rouleaux", "Thermiques organisés en rouleaux", "Coupe perpendiculaire au vent moyen · circulation transversale", rouleaux),
    ("inversion", "Érosion d’une inversion de surface", "Profil illustratif · évolution depuis la fin de nuit", inversion),
    ("brises", "Une brise marine rencontre le vent des terres", "Coupe côte–intérieur · suivre le passage de la limite à la station", brise),
]


def render():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, title, caption, scene in SCENES:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        fig.subplots_adjust(left=.14, right=.95, top=.78, bottom=.22)
        fig.text(.10, .91, title, weight="bold", fontsize=18, color=INK)
        fig.text(.10, .83, caption, fontsize=11, color=INK)
        fig.text(.10, .035, "Schéma de principe · évolution idéalisée", color=INK, fontsize=9)
        writer = FFMpegWriter(fps=6, codec="libx264",
                              extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
        with writer.saving(fig, OUT / f"{name}.mp4", dpi=120):
            for i, phase in enumerate(np.linspace(0, 1, 43)):
                ax.clear()
                scene(ax, phase)
                writer.grab_frame()
                if i == 30:
                    fig.savefig(OUT / f"{name}.png", dpi=120)
        plt.close(fig)


if __name__ == "__main__":
    render()
