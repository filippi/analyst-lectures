"""Cartes et graphiques à partir des champs archivés, nord en haut."""
import json
from functools import lru_cache

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.ticker import FuncFormatter
import numpy as np
from PIL import Image

from synoptique.parcours import (
    OUT,
    BRIEFS,
    ensemble,
    forecast,
    fr,
    rows,
    shift,
    wind_votes,
)

BLUE, ORANGE, PLUM, INK, SOFT = "#22688e", "#9f552a", "#824c70", "#213945", "#58707a"
COAST = json.loads((OUT / "fond.json").read_text())
GE = np.load(OUT / "cartes_gefs.npz")
ERA = np.load(OUT / "analyses.npz")
MEM = rows("membres.csv")
LEVELS = [-8, -4, 0, 4, 8, 12, 16, 20, 24, 28, 32]
COLORS = [
    "#829bb9",
    "#a5bfd1",
    "#c8dde3",
    "#e0ebe5",
    "#edf0d5",
    "#f8e6ab",
    "#f3c58b",
    "#e79e73",
    "#d27564",
    "#b45058",
]
COLORMAP = ListedColormap(COLORS)
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.edgecolor": "#b9c7ca",
        "text.color": INK,
        "xtick.color": SOFT,
        "ytick.color": SOFT,
        "axes.labelcolor": INK,
    }
)


def basemap(ax, extent):
    ax.add_collection(
        LineCollection(COAST, colors="#647a82", linewidths=0.48, zorder=3)
    )
    xmin, xmax, ymin, ymax = extent
    ax.set(xlim=(xmin, xmax), ylim=(ymin, ymax), aspect=1.38)
    ax.xaxis.set_major_formatter(
        FuncFormatter(
            lambda x, _: f"{abs(x):g}°" + (" O" if x < 0 else " E" if x > 0 else "")
        )
    )
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:g}° N"))
    ax.tick_params(labelsize=9, length=2)
    if ymin < 44.92 < ymax and xmin < -1.04 < xmax:
        ax.plot(-1.04, 44.92, "o", ms=5, color="white", mec=INK, zorder=6)
        ax.annotate(
            "Saumos",
            (-1.04, 44.92),
            xytext=(5, -9),
            textcoords="offset points",
            fontsize=9,
            zorder=6,
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.5),
        )


def fieldmap(fig, ax, d, i, layer=2):
    x, y = d["lon"], d["lat"]
    z = d["z500"][i] / 10
    p = d["mslp"][i]
    t = d["t850"][i]
    if layer >= 2:
        im = ax.contourf(x, y, t, levels=LEVELS, cmap=COLORMAP, extend="both")
        cax = fig.add_axes([0.092, 0.07, 0.37, 0.025])
        fig.colorbar(im, cax=cax, orientation="horizontal", ticks=[0, 8, 16, 24, 32])
        cax.tick_params(labelsize=8)
        cax.set_title("Température à 850 hPa (°C)", fontsize=10, pad=3)
    lines = ax.contour(
        x,
        y,
        z,
        levels=np.arange(504, 603, 6),
        colors=BLUE,
        linewidths=0.9,
        linestyles="--",
        zorder=4,
    )
    ax.clabel(lines, fmt="%d", fontsize=7)
    if layer >= 1:
        lines = ax.contour(
            x,
            y,
            p,
            levels=np.arange(964, 1041, 4),
            colors=INK,
            linewidths=0.85,
            zorder=4,
        )
        ax.clabel(lines, fmt="%d", fontsize=7)
    basemap(ax, (-38, 17, 36, 70))


def textbox(ax, x, y, t, **kwargs):
    ax.text(x, y, t, transform=ax.transAxes, ha="left", va="top", **kwargs)


def right(fig):
    ax = fig.add_axes([0.54, 0.12, 0.43, 0.78])
    ax.axis("off")
    return ax


def textline(ax, y, key, val):
    textbox(ax, 0.02, y, key, color=SOFT, fontsize=12)
    textbox(ax, 0.50, y, val, color=INK, fontsize=14, weight="bold")


def temp(index, layer=2, bulletin=False):
    fig = plt.figure(figsize=(13, 4.55))
    ax = fig.add_axes([0.06, 0.22, 0.46, 0.74])
    fieldmap(fig, ax, GE, index, layer)
    pane = right(fig)
    r = forecast(index * 3)
    h = index * 3 + 2
    if layer >= 1:
        row = next(
            r for r in MEM if r["membre"] == "gec00" and int(r["heure_Paris"]) == h
        )
        if row["bord"] == "0":
            ax.text(
                float(row["lon_min"]),
                float(row["lat_min"]),
                "D",
                color=PLUM,
                weight="bold",
                ha="center",
                va="center",
                zorder=8,
                bbox=dict(fc="white", ec=PLUM, boxstyle="circle,pad=.12"),
                fontsize=11,
            )
    if bulletin:
        textbox(
            pane,
            0.02,
            0.99,
            f"Saumos   ·   validité {h:02} h",
            fontsize=19,
            weight="bold",
        )
        textbox(
            pane,
            0.02,
            0.83,
            f"AROME du {r['cycle_UTC'][8:10]} à {r['cycle_UTC'][-2:]} UTC   ·   H+{r['echeance_h']}",
            fontsize=12,
            color=BLUE,
        )
        textline(
            pane,
            0.65,
            "Air à 2 m",
            f"{fr(r['temperature_2m'])} °C   /   {r['relative_humidity_2m']} % HR",
        )
        textline(
            pane,
            0.49,
            "Vent à 10 m",
            f"{fr(r['wind_speed_10m'])} km/h   ·   {r['wind_direction_10m']}°",
        )
        textline(pane, 0.33, "Rafale prévue", f"{fr(r['wind_gusts_10m'])} km/h")
        n, w, den, _ = ensemble(h)
        textbox(
            pane,
            0.02,
            0.115,
            f"GEFS      CAPE ≥ 500 J/kg   {n}/31        Pluie ≥ 1 mm   {w}/{den}",
            color=PLUM,
            fontsize=12,
            weight="bold",
        )
    else:
        textbox(pane, 0.02, 0.98, "Contrôle GEFS", fontsize=21, weight="bold")
        textbox(
            pane,
            0.02,
            0.81,
            f"24 juillet à 12 UTC   →   25 juillet à {h:02} h de Paris",
            color=BLUE,
            fontsize=13,
        )
        iy, ix = np.where(GE["lat"] == 45)[0][0], np.where(GE["lon"] == -1)[0][0]
        textline(
            pane, 0.61, "Z500 · tirets bleus", f"{fr(GE['z500'][index,iy,ix]/10)} dam"
        )
        if layer >= 1:
            textline(
                pane,
                0.43,
                "Pression · traits noirs",
                f"{fr(GE['mslp'][index,iy,ix])} hPa",
            )
        if layer >= 2:
            textline(pane, 0.25, "T850 · couleurs", f"{fr(GE['t850'][index,iy,ix])} °C")
        textbox(
            pane,
            0.02,
            0.06,
            "Valeurs au point 45° N, 1° O  ·  D = minimum nord-européen intérieur",
            color=SOFT,
            fontsize=10,
        )
    return fig


def mask_z(z):
    # Axe nord croissant, 30 mailles de 0,5° pour 15° de latitude.
    mid = (ERA["lat"] >= 45) & (ERA["lat"] <= 57)
    ii = np.nonzero(mid)[0]
    good = ((z[ii] - z[ii - 30]) / 15 > 0) & ((z[ii + 30] - z[ii]) / 15 < -10)
    return good & (ERA["lon"] >= -30) & (ERA["lon"] <= 10)


def block(i):
    fig = plt.figure(figsize=(13, 4.55))
    ax = fig.add_axes([0.055, 0.15, 0.46, 0.8])
    pane = right(fig)
    z = ERA["z500"][i]
    x = ERA["lon"]
    y = ERA["lat"]
    lo = ax.contour(
        x, y, z / 10, levels=np.arange(504, 605, 6), colors=BLUE, linewidths=1
    )
    ax.clabel(lo, fmt="%d", fontsize=8)
    mask = mask_z(z)
    yy = y[(y >= 45) & (y <= 57)]
    ax.contourf(
        x, yy, mask.astype(float), levels=[0.5, 1.5], colors=["#f1bc64"], alpha=0.76
    )
    basemap(ax, (-38, 17, 36, 70))
    textbox(
        pane, 0.02, 0.98, "Z500 et inversion de gradient", fontsize=19, weight="bold"
    )
    textbox(
        pane,
        0.02,
        0.79,
        f"ERA5T   ·   {ERA['dates'][i][6:8]} juillet à 12 UTC",
        color=BLUE,
        fontsize=14,
    )
    textline(pane, 0.60, "Cases détectées", f"{np.sum(mask)} / {mask.shape[0]*81}")
    textbox(
        pane,
        0.02,
        0.42,
        "En ocre, Z500 augmente vers le nord au sud\nde la case, puis décroît de plus de 10 m\npar degré au nord.",
        fontsize=13,
        linespacing=1.45,
    )
    textbox(
        pane,
        0.02,
        0.12,
        "Fenêtre du test : 45–57° N, 30° O–10° E",
        color=SOFT,
        fontsize=12,
    )
    return fig


def climate(stage):
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.55))
    fig.subplots_adjust(left=0.085, right=0.97, bottom=0.18, top=0.82, wspace=0.31)
    for ax, r, title, unit in zip(
        axes,
        sorted(rows("climat.csv"), key=lambda r: r["champ"], reverse=True),
        ["Moyenne des maximales", "Cumul de pluie"],
        ["°C", "mm"],
    ):
        vals = [float(r["moyenne_reference"]), float(r["valeur_2026"])]
        ax.barh(
            [1, 0][: stage + 1],
            vals[: stage + 1],
            color=["#bbcbd3", BLUE][: stage + 1],
            height=0.45,
        )
        for j, v in enumerate(vals[: stage + 1]):
            ax.text(v + 0.5, 1 - j, fr(v) + " " + unit, va="center", weight="bold")
        ax.set(
            yticks=[0, 1],
            yticklabels=["2026", "1991–2020"],
            ylim=(-0.5, 1.5),
            xlim=(0, max(vals) * 1.29),
            xlabel=unit,
        )
        ax.set_title(title, fontsize=17)
        ax.spines[["top", "right"]].set_visible(False)
    return fig


def tracks(index):
    fig = plt.figure(figsize=(13, 4.55))
    ax = fig.add_axes([0.06, 0.14, 0.45, 0.77])
    pane = right(fig)
    basemap(ax, (-18, 14, 57, 68))
    for member in sorted({r["membre"] for r in MEM}):
        pts = [
            r
            for r in MEM
            if r["membre"] == member and int(r["heure_Paris"]) <= 2 + index * 3
        ]
        x = [float(r["lon_min"]) if r["bord"] == "0" else np.nan for r in pts]
        y = [float(r["lat_min"]) if r["bord"] == "0" else np.nan for r in pts]
        ctl = member == "gec00"
        ax.plot(
            x,
            y,
            color=ORANGE if ctl else BLUE,
            alpha=1 if ctl else 0.24,
            lw=2.2 if ctl else 0.8,
        )
        ax.scatter(
            x[-1],
            y[-1],
            s=28 if ctl else 12,
            alpha=1 if ctl else 0.55,
            color=ORANGE if ctl else BLUE,
            zorder=5 if ctl else 4,
        )
    h = 2 + index * 3
    _, _, _, p = ensemble(h)
    borders = sum(int(r["bord"]) for r in MEM if int(r["heure_Paris"]) == h)
    textbox(pane, 0.02, 0.99, "Dépression nord-européenne", fontsize=20, weight="bold")
    textbox(
        pane,
        0.02,
        0.80,
        f"Minima prévus à {h:02} h de Paris   ·   GEFS",
        fontsize=14,
        color=BLUE,
    )
    textline(pane, 0.60, "Minimum < 985 hPa", f"{p}/31   ·   {p/31:.0%}")
    textline(pane, 0.43, "Minima sur la limite", f"{borders}/31")
    textbox(
        pane,
        0.02,
        0.24,
        "Chaque ligne relie les minima intérieurs d’un membre.\nUn point au bord interrompt le tracé. Le contrôle est ocre.",
        fontsize=12,
        linespacing=1.5,
    )
    return fig


def fan():
    fig, ax = plt.subplots(figsize=(13, 4.55))
    fig.subplots_adjust(left=0.08, right=0.96, bottom=0.17, top=0.9)
    h = np.arange(2, 24, 3)
    for k, color, title in [
        (0, ORANGE, "CAPE ≥ 500 J/kg · Gironde"),
        (1, BLUE, "Pluie ≥ 1 mm / 3 h · Gironde"),
        (3, PLUM, "PNM minimale < 985 hPa · Nord-Europe"),
    ]:
        values = [ensemble(t) for t in h]
        ax.plot(
            h,
            [100 * v[k] / (v[2] if k == 1 else 31) for v in values],
            "-o",
            label=title,
            color=color,
        )
    ax.set(
        xticks=h,
        xlabel="Heure de validité à Paris",
        ylabel="Membres répondant au critère (%)",
        ylim=(-5, 106),
    )
    ax.plot(
        h,
        [100 * wind_votes(t) / 31 for t in h],
        "-o",
        color="#478071",
        label="Bascule ≥ 45° / 3 h · Gironde",
    )
    ax.grid(axis="y", alpha=0.2)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=4, fontsize=9)
    return fig


def check(stage):
    if stage == 2:
        fig = plt.figure(figsize=(13, 4.55))
        ax = fig.add_axes([0.065, 0.16, 0.53, 0.73])
        pane = fig.add_axes([0.68, 0.17, 0.31, 0.72])
        pane.axis("off")
        import csv

        with (OUT.parent / "radar/sommets.csv").open() as f:
            series = [r for r in csv.DictReader(f) if r["seuil_dBZ"] == "10"]
        x = np.arange(len(series)) * 5
        ax.plot(
            x,
            [float(r["centre_m_MSL"] or "nan") / 1000 for r in series],
            "-o",
            ms=3,
            color=BLUE,
        )
        ax.axvline(61 + 26 / 60, color=ORANGE, ls="--")
        ax.set(
            xticks=[0, 30, 60, 90, 120, 150, 180],
            xticklabels=["18 h", "18:30", "19 h", "19:30", "20 h", "20:30", "21 h"],
            ylabel="Altitude (km MSL)",
            xlabel="Fin du volume · heure de Paris",
        )
        textbox(pane, 0, 0.92, "Rejeu radar · seuil 10 dBZ", fontsize=16, weight="bold")
        textbox(
            pane,
            0,
            0.69,
            "18 h 45       6,75 km\n19 h 01       Première détection électrique*\n19 h 25       10,93 km",
            fontsize=12,
            linespacing=2,
        )
        textbox(
            pane,
            0,
            0.21,
            "* Dans le disque de 12 km depuis 16 h.\nSource : Météorage, relevé du RETEX.",
            fontsize=10,
        )
        return fig
    fig, ax = plt.subplots(figsize=(13, 4.55))
    fig.subplots_adjust(left=0.09, right=0.94, top=0.87, bottom=0.17)
    key, obs, unit = (
        ("temperature_2m", "T", "Température (°C)")
        if stage == 0
        else ("relative_humidity_2m", "U", "Humidité relative (%)")
    )
    h = np.arange(2, 24, 3)
    ax.plot(
        h,
        [float(forecast(t - 2, "Bordeaux-Mérignac")[key]) for t in h],
        "-o",
        color=BLUE,
        label="AROME · maille de Mérignac",
    )
    ax.plot(
        h,
        [float(r[obs]) for r in rows("station.csv")],
        "-s",
        color=ORANGE,
        label="Station de Bordeaux-Mérignac",
    )
    ax.axvline(14, color=SOFT, linestyle=":")
    ax.set(xticks=h, xlabel="Heure de Paris", ylabel=unit)
    ax.grid(axis="y", alpha=0.2)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.20), ncol=2)
    return fig


def nearby(index):
    fig = plt.figure(figsize=(13, 4.55))
    ax = fig.add_axes([0.075, 0.15, 0.43, 0.75])
    pane = right(fig)
    sample = [r for r in rows("arome.csv") if int(r["bulletin_Paris"]) == index * 3]
    for r in sample:
        # Distances locales en kilomètres ; les flèches indiquent la destination du flux.
        x = (float(r["lon"]) + 1.04) * 111.2 * np.cos(np.deg2rad(44.92))
        y = (float(r["lat"]) - 44.92) * 111.2
        direction = np.deg2rad(float(r["wind_direction_10m"]))
        speed = float(r["wind_speed_10m"])
        ax.quiver(
            x,
            y,
            -speed * np.sin(direction),
            -speed * np.cos(direction),
            angles="xy",
            scale_units="xy",
            scale=3.0,
            width=0.006,
            color=BLUE,
        )
        ax.plot(x, y, ".", color=INK, ms=5)
        ax.annotate(
            r["site"],
            (x, y),
            xytext=(-3, -12),
            textcoords="offset points",
            ha="center",
            fontsize=9,
        )
    ax.set(
        aspect="equal",
        xlim=(-20, 39),
        ylim=(-30, 12),
        ylabel="Nord (km)",
        xlabel="Est (km) depuis Saumos",
    )
    ax.grid(alpha=0.12)
    ax.quiver(
        -17, 8, 5, 0, angles="xy", scale_units="xy", scale=1, color=INK, width=0.006
    )
    ax.text(-11, 8, "15 km/h", va="center", fontsize=9)
    h = 2 + 3 * index
    r = forecast(3 * index)
    textbox(
        pane,
        0.02,
        0.99,
        f"Vent prévu à 10 m   ·   {h:02} h",
        fontsize=19,
        weight="bold",
    )
    textbox(
        pane,
        0.02,
        0.80,
        "Six mailles AROME, flèches dirigées vers l’aval.",
        fontsize=13,
        color=BLUE,
    )
    textline(
        pane,
        0.59,
        "Saumos",
        f"{fr(r['wind_speed_10m'])} km/h   ·   de {r['wind_direction_10m']}°",
    )
    textline(
        pane,
        0.41,
        "Le Porge",
        f"{fr(forecast(3*index,'Le Porge')['wind_speed_10m'])} km/h",
    )
    textbox(
        pane,
        0.02,
        0.22,
        "Une inflexion entre ces six points invite à chercher\nla limite sur des stations intermédiaires.",
        fontsize=13,
        linespacing=1.5,
    )
    return fig


def votes(index):
    fig, ax = plt.subplots(figsize=(13, 4.55))
    fig.subplots_adjust(left=0.18, right=0.9, bottom=0.22, top=0.83)
    h = 2 + 3 * index
    items = [r for r in MEM if int(r["heure_Paris"]) == h]
    for j, (key, rule, col) in enumerate(
        [
            ("low_hpa", lambda v: v < 985, PLUM),
            ("cape_J_kg", lambda v: v >= 500, ORANGE),
            ("pluie_3h_mm", lambda v: v >= 1, BLUE),
            ("rotation_deg", None, "#478071"),
        ]
    ):
        yes = 0
        valid = 0
        for i, r in enumerate(items):
            v = r[key]
            ok = shift(r) if rule is None else v != "" and rule(float(v))
            ax.scatter(
                i,
                3 - j,
                color=col if ok else "#d7dfe3",
                s=73,
                marker="x" if v == "" else "o",
            )
            yes += int(ok)
            valid += int(v != "")
        ax.text(
            31,
            3 - j,
            f"{yes}/{valid}    {100*yes/valid:.0f} %",
            va="center",
            weight="bold",
            color=col,
        )
    ax.set(
        yticks=[0, 1, 2, 3],
        yticklabels=[
            "Bascule ≥ 45° / 3 h",
            "Pluie ≥ 1 mm / 3 h",
            "CAPE ≥ 500 J/kg",
            "Minimum < 985 hPa",
        ],
        xlim=(-1, 35.8),
        ylim=(-0.5, 3.5),
        xticks=[0, 5, 10, 15, 20, 25, 30],
        xticklabels=["Contrôle", "05", "10", "15", "20", "25", "30"],
        xlabel="Membres du cycle du 24 juillet à 12 UTC",
    )
    ax.set_title(
        f"À {h:02} h de Paris, quels membres remplissent chaque condition ?",
        fontsize=16,
        weight="bold",
    )
    ax.spines[["top", "right", "left"]].set_visible(False)
    return fig


@lru_cache(maxsize=3)
def panel(kind, step):
    if kind == "climat":
        fig = climate(step)
    elif kind == "blocage":
        fig = block(step)
    elif kind == "cartes":
        fig = temp(4, step)
    elif kind == "arrivee":
        fig = temp(step)
    elif kind == "pistes":
        fig = tracks(step)
    elif kind == "ensemble":
        fig = fan()
    elif kind == "verification":
        fig = check(step)
    elif kind == "local":
        fig = nearby(step)
    elif kind == "votes":
        fig = votes(step)
    else:
        fig = temp(step, bulletin=True)
    fig.canvas.draw()
    image = np.asarray(fig.canvas.buffer_rgba()).copy()
    plt.close(fig)
    return image


def save_figures():
    for name, k, s in [
        ("situation-17h", "bulletin", 5),
        ("ensemble", "ensemble", 0),
        ("trajectoires", "pistes", 7),
        ("blocage", "blocage", 4),
    ]:
        Image.fromarray(panel(k, s)).convert("RGB").save(OUT / (name + ".png"))
