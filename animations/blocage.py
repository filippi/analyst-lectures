"""North Fork, septembre 1988. Rejeu hors ligne à partir des trois séries publiées.

Voir FR/blocage.md pour les requêtes NOAA et le tableau 1b de Rothermel et al.
Le fond de côte est l'extrait Natural Earth 1:110m (lon −140 à −90, lat 30 à 60).
"""
import csv
import json
from datetime import datetime, timedelta
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
import numpy as np
from scipy.io import netcdf_file

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets" / "yellowstone"
OUT = ROOT / "assets" / "figures"
STATIONS = {"USC00489905": ("Mammoth", "#007489", "o"),
            "USC00485345": ("Lake Yellowstone", "#61518c", "s")}


def read_csv(name):
    with (DATA / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def render():
    with netcdf_file(DATA / "z500.nc", mmap=False) as ds:
        fields = ds.variables["hgt"][:, 0].copy()
        lon = ds.variables["lon"][:].copy() - 360
        lat = ds.variables["lat"][:].copy()
        dates = [(datetime(1800, 1, 1) + timedelta(hours=float(h))).date()
                 for h in ds.variables["time"][:]]
    coast = json.loads((DATA / "cote.geojson").read_text())["coordinates"]
    growth = {r["date"]: int(r["surface_ajoutee_ha"]) for r in read_csv("north-fork.csv")}
    rain = {(r["STATION"], r["DATE"]): r for r in read_csv("precipitations.csv")}
    days = [d.day for d in dates]
    fig = plt.figure(figsize=(11, 6.8))
    grid = fig.add_gridspec(2, 2, left=.08, right=.97, top=.79, bottom=.22,
                            width_ratios=[1.05, 1], wspace=.28, hspace=.67)
    chart = fig.add_subplot(grid[0, 1])
    fire = fig.add_subplot(grid[1, 1], sharex=chart)
    panel = fig.add_subplot(grid[:, 0])
    fig.text(.08, .93, "Yellowstone  /  North Fork Fire", fontsize=20, weight="bold")
    date_label = fig.text(.08, .865, "", fontsize=14)
    note = fig.text(.08, .115, "", fontsize=12, weight="bold")
    fig.text(.08, .038, "Z500 : NCEP–NCAR R1   ·   Stations : NOAA GHCN-D   ·   Emprise : Rothermel et al., tableau 1b", fontsize=10)
    levels = np.arange(5100, 6121, 60)
    rain_lines = {}
    for station, (name, color, marker) in STATIONS.items():
        rain_lines[station], = chart.plot([], [], marker=marker, color=color, label=name,
                                         lw=1.5, markersize=4, markerfacecolor="white")
    chart.legend(loc="upper left", frameon=False, fontsize=9)
    chart.set_title("Précipitations au relevé de 8 h (mm)", loc="left")
    fire.set_title("Extension quotidienne du feu (milliers d’ha)", loc="left")
    chart.set_ylim(-.45, 7.5)
    fire.set_ylim(0, 65)
    fire.set_xlabel("Septembre 1988")
    for axis in (chart, fire):
        axis.set_xlim(days[0]-.6, days[-1]+.6)
        axis.set_xticks(days[::2])
        axis.grid(axis="y", alpha=.22)
        axis.spines[["top", "right"]].set_visible(False)
    bars = fire.bar(days, [growth[d.isoformat()]/1000 for d in dates], color="#ac652c", width=.72)
    OUT.mkdir(exist_ok=True, parents=True)
    writer = FFMpegWriter(fps=1, codec="libx264", extra_args=["-pix_fmt","yuv420p","-movflags","+faststart"])
    with writer.saving(fig, OUT / "blocage.mp4", dpi=120):
        for i, dt in enumerate(dates):
            panel.clear()
            contours = panel.contour(lon, lat, fields[i], levels=levels, colors="#426b83", linewidths=1)
            panel.clabel(contours, fontsize=8, fmt="%d")
            for segment in coast:
                panel.plot(*zip(*segment), color="#384349", lw=1.1)
            panel.plot(-110.6, 44.6, marker="*", color="#a03d20", markersize=11)
            panel.annotate("Yellowstone", (-110.6,44.6), xytext=(5,4), textcoords="offset points", fontsize=9,
                           bbox=dict(facecolor="white", alpha=.75, linewidth=0, pad=.5))
            panel.set(xlim=(-140,-90), ylim=(30,60), aspect=1/np.cos(np.deg2rad(45)))
            panel.set_xticks([-140,-120,-100], ["140° O","120° O","100° O"])
            panel.set_yticks([30,40,50,60], ["30° N","40° N","50° N","60° N"])
            panel.set_title("Altitude de la surface 500 hPa (m)", loc="left", fontsize=12)
            date_label.set_text(f"{dt.day} septembre 1988")
            for station, line in rain_lines.items():
                values = [float(rain[station, d.isoformat()]["PRCP"]) for d in dates[:i+1]]
                line.set_data(days[:i+1], values)
            for j, bar in enumerate(bars):
                bar.set_visible(j <= i)
            if dt.day < 6:
                message = "Avant la rupture  ·  Le feu gagne déjà du terrain."
            elif dt.day <= 8:
                message = "6–7 septembre  ·  Les vents de sud-ouest poussent le feu vers Old Faithful."
            elif dt.day == 9:
                message = "9 septembre  ·  Plus forte extension cartographiée de la séquence."
            elif dt.day == 10:
                message = "Nuit du 9 au 10  ·  Le feu atteint les accès de Mammoth."
            else:
                message = "Après le retour des précipitations  ·  La croissance ralentit et reste irrégulière."
            note.set_text(message)
            for _ in range(2):
                writer.grab_frame()
    fig.savefig(OUT / "blocage.png", dpi=120)
    plt.close(fig)


if __name__ == "__main__":
    render()
