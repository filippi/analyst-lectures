"""Rejeu du 7 février 2009 à Kilmore East en heure d'été du Victoria.

Cruz et al. (2012), https://doi.org/10.1016/j.foreco.2012.02.035
Tableau A2 : relevés horaires (température, provenance du vent).
Section 3.2 : heures de passage aux stations. Section 3.4.8 : surfaces
cumulées reconstituées. Aucun contour ni relevé intermédiaire n'est interpolé.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter

OUT = Path(__file__).resolve().parents[1] / "assets" / "figures"
INK = "#263c48"
GOLD = "#c88729"
BLUE = "#186785"
# Heure entière AEDT, température en °C, provenance du vent.
STATIONS = {
    "Coldstream": (BLUE, "o", 17 + 48 / 60, [
        (16, 43.2, "N"), (17, 43.0, "N"), (18, 32.8, "SO"), (19, 30.0, "ESE")]),
    "Kilmore Gap": ("#8b5924", "s", 18 + 13 / 60, [
        (16, 41.6, "NO"), (17, 40.6, "NO"), (18, 40.1, "NO"), (19, 27.9, "SSO")]),
}
AREA = [(18, 27180, "27 180 ha"), (19, 63000, "≈ 63 000 ha")]


def draw(fig, axes, current):
    for axis in axes:
        axis.clear()
        axis.spines[["top", "right", "left"]].set_visible(False)
        axis.spines["bottom"].set_color("#cdd9db")
        axis.tick_params(length=0, pad=6, colors=INK)
        axis.set_xlim(15.85, 19.36)
        axis.set_xticks(range(16, 20), [f"{h} h" for h in range(16, 20)])
        axis.grid(axis="x", color="#e1e9e9", linewidth=.8)
        axis.set_axisbelow(True)
    temperature, area = axes
    temperature.set_title("Température et provenance du vent", loc="left", color=INK, fontsize=14)
    temperature.set_ylim(25, 47)
    temperature.set_yticks([28, 32, 36, 40, 44], [f"{t} °C" for t in (28, 32, 36, 40, 44)])
    temperature.tick_params(labelbottom=False)
    for name, (color, marker, passage, readings) in STATIONS.items():
        visible = [(h, t, d) for h, t, d in readings if h <= current]
        temperature.scatter([h for h, _, _ in visible], [t for _, t, _ in visible],
                            color=color, marker=marker, s=48, label=name)
        for h, t, direction in visible:
            above = name == "Coldstream"
            temperature.annotate(direction, (h, t), xytext=(0, 7 if above else -8),
                                 textcoords="offset points", ha="center",
                                 va="bottom" if above else "top", fontsize=9, color=color)
        if current >= passage:
            temperature.axvline(passage, lw=1.4, ls="--", color=color)
            minutes = round(60 * (passage % 1))
            temperature.text(passage, 46, f"{int(passage)} h {minutes:02d}", ha="center",
                             color=color, fontsize=10, backgroundcolor="white")
    temperature.legend(loc="lower left", frameon=False, handletextpad=.3, ncol=2)
    area.set_title("Surface cumulée dans le périmètre reconstitué", loc="left", color=INK, fontsize=14)
    area.set_ylim(0, 76000)
    area.set_yticks([0, 30000, 60000], ["0", "30 000 ha", "60 000 ha"])
    for hour, hectares, label in AREA:
        if current >= hour:
            area.bar(hour, hectares, width=.16, color=GOLD)
            area.annotate(label, (hour, hectares), xytext=(0, 5), textcoords="offset points",
                          ha="center", color=INK, fontsize=10)
    area.set_xlabel("7 février 2009 · heure locale du Victoria (UTC + 11 h)")
    minute = round(60 * (current % 1))
    fig.suptitle(f"Kilmore East     {int(current):02d} h {minute:02d}", x=.13, ha="left",
                 fontsize=21, weight="bold", color=INK)


def render():
    fig, axes = plt.subplots(2, 1, figsize=(9, 6), gridspec_kw={"height_ratios": [1.35, 1]})
    fig.subplots_adjust(left=.13, right=.95, top=.83, bottom=.16, hspace=.36)
    fig.text(.13, .025, "Traits interrompus : passage aux stations.   Source : Cruz et al. (2012).",
             fontsize=9, color=INK)
    OUT.mkdir(exist_ok=True, parents=True)
    writer = FFMpegWriter(fps=1, codec="libx264",
                          extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    moments = sorted({16, 17, 18, 19, *(s[2] for s in STATIONS.values())})
    with writer.saving(fig, OUT / "kilmore.mp4", dpi=130):
        for moment in moments:
            draw(fig, axes, moment)
            for _ in range(3):
                writer.grab_frame()
    fig.savefig(OUT / "kilmore.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    render()
