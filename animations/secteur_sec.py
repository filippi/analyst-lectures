"""Rejeu des cinq échéances du tableau 2 de Lindley et al. (2006).

Source : https://nwafiles.nwas.org/file/nwafiles/ej/pdf/2006-EJ7.pdf
Station ASOS KLBB et modèle 40NAM initialisé le 1er janvier à 00 UTC.
Chaque image ajoute un relevé publié. Les segments servent de guides visuels.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter

OUT = Path(__file__).resolve().parents[1] / "assets" / "figures"
HOURS = (12, 15, 18, 21, 24)
SERIES = (
    ("Humidité relative à 2 m (%)", (33, 34, 28, 25, 27), (26, 16, 6, 6, 7)),
    ("Vent soutenu à 10 m (kt)", (15, 18, 20, 23, 15), (13, 20, 35, 35, 23)),
)


def render():
    fig, axes = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
    fig.subplots_adjust(left=.09, right=.95, top=.79, bottom=.13, hspace=.50)
    fig.text(.09, .94, "Lubbock  ·  1ᵉʳ janvier 2006", fontsize=19, weight="bold")
    live = []
    for axis, (label, forecast, _) in zip(axes, SERIES):
        axis.set_title(label, loc="left", fontsize=13)
        axis.plot(HOURS, forecast, "s--", color="#947032", lw=1.6, label="Prévision NAM de 00 h UTC")
        line, = axis.plot([], [], "o-", color="#176989", lw=2.5, label="Station de Lubbock (KLBB)")
        live.append(line)
        axis.set(ylim=(0, 40), yticks=range(0, 41, 10), xlim=(11.5, 24.5))
        axis.grid(axis="y", color="#dce4e6")
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].legend(loc="lower left", bbox_to_anchor=(-.01, 1.18), ncol=2, frameon=False)
    axes[-1].set_xticks(HOURS, ["12 h", "15 h", "18 h", "21 h", "00 h (+1 j)"])
    axes[-1].set_xlabel("Heure UTC")
    fig.text(.09, .025, "Source : Lindley et al. (2006), tableau 2. Un relevé toutes les trois heures.", size=9)
    OUT.mkdir(parents=True, exist_ok=True)
    writer = FFMpegWriter(fps=1, codec="libx264", extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    with writer.saving(fig, OUT / "secteur_sec.mp4", dpi=130):
        for count in range(1, len(HOURS) + 1):
            for line, (_, _, observed) in zip(live, SERIES):
                line.set_data(HOURS[:count], observed[:count])
            for _ in range(2):
                writer.grab_frame()
    fig.savefig(OUT / "secteur_sec.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    render()
