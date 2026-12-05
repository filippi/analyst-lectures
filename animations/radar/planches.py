"""Planches du cours. Les champs sont toujours représentés sur une grille nord en haut."""
import csv
from functools import lru_cache
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Circle
from matplotlib.ticker import FuncFormatter
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "assets/radar"
DATA = np.load(OUT / "secteur.npz")
INK, BLUE, GOLD, PLUM, PALE = "#213540", "#246c90", "#ab641a", "#784866", "#e7edf0"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 13,
        "axes.edgecolor": "#a7b5bc",
        "axes.labelcolor": INK,
        "text.color": INK,
        "xtick.color": INK,
        "ytick.color": INK,
    }
)
STYLE = {
    "z": (
        [5, 10, 15, 20, 30, 40, 50, 70],
        ["#cddfe9", "#94bdd2", "#568fae", "#266687", "#e1b061", "#ba6843", "#713954"],
        "Réflectivité (dBZ)",
    ),
    "rho": (
        [0.30, 0.45, 0.6, 0.75, 0.85, 0.93, 0.97, 1.001],
        ["#623957", "#996986", "#c79ab3", "#dac3ca", "#a9c5d2", "#608da5", "#305e7c"],
        "Corrélation ρHV",
    ),
    "v": (
        [-60, -8, -4, -2, 0, 2, 4, 8, 61],
        [
            "#78354a",
            "#b56155",
            "#da9073",
            "#efc1a8",
            "#bddbe3",
            "#7bb3c5",
            "#488496",
            "#28596f",
        ],
        "Vitesse radiale PAG (m/s)",
    ),
}


def read(name):
    with (OUT / name).open() as stream:
        return list(csv.DictReader(stream))


META = {row["key"]: row for row in read("tours.csv")}
TOPS = read("sommets.csv")
COUNTS = read("portes_hautes.csv")


def number(value, digits=1):
    return f"{float(value):.{digits}f}".replace(".", ",")


def clock(row):
    t = row["acquisition_utc"][11:19]
    return f"{int(t[:2])+2:02}{t[2:]}"


def map_panel(fig, ax, key, *, threshold=5, marker=False, disk=False):
    row = META[key]
    field = key.split("_")[-1]
    z = DATA[key.rsplit("_", 1)[0] + "_z"]
    values = DATA[key]
    bounds, colors, unit = STYLE[field]
    good = np.isfinite(values) & (z >= (threshold if field == "z" else 10))
    if field == "rho":
        good &= (values >= 0) & (values <= 1)
    cmap = ListedColormap(colors)
    ax.set_facecolor("#f1f3f4")
    im = ax.imshow(
        np.ma.masked_where(~good, values),
        origin="lower",
        extent=[-12.125, 12.125, -12.125, 12.125],
        cmap=cmap,
        norm=BoundaryNorm(bounds, cmap.N, clip=True),
        interpolation="nearest",
    )
    if disk:
        ax.add_patch(Circle((0, 0), 12, fill=False, ls="--", color=INK, lw=0.9))
    if marker:
        ax.scatter(0, 0, marker="o", s=95, lw=2.2, facecolor="none", edgecolor="white")
        ax.scatter(0, 0, marker="o", s=95, lw=0.9, facecolor="none", edgecolor=INK)
        ax.annotate(
            "A",
            (0, 0),
            xytext=(8, 5),
            textcoords="offset points",
            weight="bold",
            bbox={"fc": "white", "ec": "none", "alpha": 0.88, "pad": 1},
        )
    ax.set(
        xticks=[-10, 0, 10], yticks=[-10, 0, 10], xlabel="Est (km)", ylabel="Nord (km)"
    )
    ax.set_title(
        f"{unit}\n{number(row['elevation_deg'])}°   ·   {clock(row)}",
        weight="bold",
        fontsize=13,
    )
    ticks = {
        "v": [-8, -4, -2, 0, 2, 4, 8],
        "rho": [0.30, 0.60, 0.85, 0.97, 1],
        "z": [5, 10, 20, 30, 40, 50],
    }[field]
    left, bottom, width, height = ax.get_position().bounds
    legend = fig.add_axes([left + width + 0.009, bottom, 0.011, height])
    bar = fig.colorbar(im, cax=legend, ticks=ticks)
    bar.ax.tick_params(labelsize=10, length=2)
    bar.ax.yaxis.set_major_formatter(
        FuncFormatter(lambda x, _: f"{x:g}".replace(".", ","))
    )


def map_row(keys, *, marker=False, disk=False, threshold=5):
    fig = plt.figure(figsize=(12.7, 4.35))
    # Une largeur physique constante facilite la comparaison entre transitions.
    centers = {1: [0.50], 2: [0.29, 0.71], 3: [0.196, 0.514, 0.832]}[len(keys)]
    for index, (center, key) in enumerate(zip(centers, keys)):
        ax = fig.add_axes([center - 0.123, 0.14, 0.233, 0.68])
        map_panel(fig, ax, key, marker=marker, disk=disk, threshold=threshold)
        if index:
            ax.set_ylabel("")
    return fig


def beams(n):
    fig, ax = plt.subplots(figsize=(12.7, 4.35))
    fig.subplots_adjust(left=0.09, right=0.94, bottom=0.17, top=0.91)
    x = np.linspace(0, 34, 170)
    from pyproj import Geod

    row = META["BORD_1700_E_z"]
    _, _, distance = Geod(ellps="WGS84").inv(
        float(row["radar_lon"]), float(row["radar_lat"]), -0.9, 44.7
    )
    d = distance / 1000
    effective = 4 / 3 * 6371
    for code, color in zip("ECB"[:n], [BLUE, GOLD, PLUM]):
        angle = float(META[f"BORD_1700_{code}_z"]["elevation_deg"])

        def height(x):
            return 0.05 + effective * (
                np.cos(np.radians(angle)) / np.cos(np.radians(angle) + x / effective)
                - 1
            )

        ax.plot(x, height(x), color=color, lw=2.8)
        ax.scatter(d, height(d), s=55, color=color)
        ax.text(
            d + 0.7,
            height(d) + 0.09,
            f"{number(angle)}°  ·  {number(height(d),2)} km",
            color=color,
        )
    ax.axvline(d, ls="--", color="#768891", lw=1)
    ax.text(d, 3.8, "Centre du secteur", ha="center", backgroundcolor="white")
    ax.scatter(0, 0.05, color=INK, clip_on=False)
    ax.set(
        xlim=(0, 34),
        ylim=(0, 4.2),
        xlabel="Distance au radar de Bordeaux (km)",
        ylabel="Altitude du centre (km MSL)",
    )
    ax.grid(axis="y", alpha=0.17)
    return fig


def history(end):
    fig, ax = plt.subplots(figsize=(12.7, 4.35))
    fig.subplots_adjust(left=0.09, right=0.97, bottom=0.18, top=0.9)
    for level, color, style in [(5, GOLD, "--"), (10, BLUE, "-")]:
        rows = [r for r in TOPS if int(r["seuil_dBZ"]) == level]
        x = np.arange(len(rows)) * 5
        h = np.array([float(r["centre_m_MSL"] or "nan") / 1000 for r in rows])
        ok = x <= end
        ax.plot(
            x[ok],
            h[ok],
            style,
            color=color,
            lw=2.1,
            marker="o",
            ms=3,
            label=f"{level} dBZ",
        )
    xs = [0, 30, 60, 90, 120, 150, 180, 195]
    ax.set(
        xticks=xs,
        xticklabels=[f"{18+t//60:02}:{t%60:02}" for t in xs],
        ylim=(0, 13),
        xlim=(-2, 197),
        ylabel="Plus haut centre retenu (km MSL)",
        xlabel="Fin nominale du volume · heure de Paris",
    )
    ax.axvline(end, color="#91a2aa", lw=1)
    ax.legend(loc="upper left", ncol=2)
    ax.grid(axis="y", alpha=0.22)
    return fig


def bracket(stage):
    fig, ax = plt.subplots(figsize=(12.7, 4.35))
    fig.subplots_adjust(left=0.12, right=0.91, bottom=0.18, top=0.93)
    row = next(
        r for r in TOPS if r["heure_Paris"] == "20:40" and r["seuil_dBZ"] == "10"
    )
    lo, hi, top = [
        float(row[k]) / 1000
        for k in (
            "centre_m_MSL",
            "centre_superieur_sous_seuil_m_MSL",
            "sommet_interpole_local_m_MSL",
        )
    ]
    zlo, zhi = [float(row[k]) for k in ("dbz", "dbz_superieur")]
    ax.axvline(10, color=GOLD, ls="--", label="Seuil de 10 dBZ")
    points = [(zlo, lo, BLUE), (zhi, hi, PLUM)][: stage + 1]
    for z, h, c in points:
        ax.scatter(z, h, color=c, s=70)
        ax.annotate(
            f"{number(h,2)} km   ·   {int(z)} dBZ",
            (z, h),
            xytext=(10, 5),
            textcoords="offset points",
            color=c,
        )
    if stage == 2:
        ax.plot([zlo, zhi], [lo, hi], color="#798c97", lw=1.6, zorder=0)
        ax.scatter(10, top, color=GOLD, s=75)
        ax.annotate(
            f"{number(top,2)} km",
            (10, top),
            xytext=(-80, -14),
            textcoords="offset points",
            color=GOLD,
            weight="bold",
        )
    ax.legend(loc="upper right")
    ax.grid(axis="y", alpha=0.2)
    ax.set(
        xlim=(-2, 19),
        ylim=(3.9, 7),
        xlabel="Réflectivité (dBZ)",
        ylabel="Altitude (km MSL)",
    )
    return fig


@lru_cache(maxsize=3)
def plate(kind, step):
    if kind == "géométrie":
        fig = beams(step + 1)
    elif kind in ("tours", "temps", "intensité"):
        if kind == "tours":
            keys = [f"BORD_1700_{c}_z" for c in "ECB"[: step + 1]]
        elif kind == "temps":
            keys = [f"BORD_{t}_C_z" for t in ("1630", "1700", "1755")[: step + 1]]
        else:
            keys = ["BORD_1700_C_z"]
        fig = map_row(
            keys,
            marker=(kind == "intensité"),
            threshold=([5, 20, 40][step] if kind == "intensité" else 5),
        )
    elif kind == "moments":
        fig = map_row(
            ["BORD_1700_C_" + k for k in ["z", "v", "rho"][: step + 1]], marker=True
        )
    elif kind == "polar":
        fig = map_row(
            ["BORD_1700_C_" + k for k in (["z"], ["rho"], ["z", "rho"])[step]],
            marker=True,
        )
    elif kind == "haut":
        times = (["1710"], ["1725"], ["1710", "1725"])[step]
        fig = map_row([f"MOMU_{t}_B_z" for t in times], disk=True)
    elif kind == "série":
        fig = history(step)
    elif kind == "encadrement":
        fig = bracket(step)
    else:
        raise KeyError(kind)
    fig.canvas.draw()
    rgba = np.asarray(fig.canvas.buffer_rgba()).copy()
    plt.close(fig)
    return rgba


def save_figures():
    from PIL import Image

    for name, kind, step in [
        ("trois-moments", "moments", 2),
        ("chronogramme", "série", 195),
    ]:
        Image.fromarray(plate(kind, step)).convert("RGB").save(OUT / (name + ".png"))


if __name__ == "__main__":
    save_figures()
