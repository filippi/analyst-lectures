"""Profil pédagogique en altitude géopotentielle, médianes par tranche de 250 m.

Avec le JSON source en argument, recalcule les médianes de la montée avant
le tracé. Sans argument, utilise le tableau dérivé versionné dans le dépôt.
"""
import csv
import json
from pathlib import Path
from statistics import median
import sys
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT / "assets/saumos/merignac-20260724.csv"
FIGURE = ROOT / "assets/saumos/merignac-20260724.svg"


def reduce_sounding(source):
    ascent, = [b for b in json.loads(source.read_text()) if b.get("metadata", {}).get("direction") == "upward"]
    if ascent["metadata"]["date"] != "2026-07-24T11:15:48Z":
        raise ValueError("Le fichier doit contenir la montée de Mérignac du 24 juillet à 11 h 15 UTC.")
    levels = ascent["levels"]
    idx = {prop["name"]: prop["index"] for prop in levels["properties"]}
    rows = []
    sample = [(row[idx["geop"]], row[idx["t"]], row[idx["td"]]) for row in levels["observations"]]
    for lo in range(0, 5000, 250):
        values = [(z,t,td) for z,t,td in sample if None not in (z,t,td) and lo <= z < lo+250]
        if values:
            z,t,td = zip(*values)
            rows.append((lo, lo+250, len(z), round(median(z),1), round(median(t)-273.15,1),
                         round(median(td)-273.15,1), round(median(a-b for a,b in zip(t,td)),1)))
    with TABLE.open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["z_min_m","z_max_m","n","z_median_m","T_median_C","Td_median_C","ecart_median_K"])
        writer.writerows(rows)


def draw():
    with TABLE.open() as stream:
        rows = list(csv.DictReader(stream))
    root = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", viewBox="0 0 640 370",
                      width="640", height="370")
    group = ET.SubElement(root,"g", {"font-family":"Helvetica,Arial,sans-serif","font-size":"16","fill":"#29495b"})
    def line(x1,y1,x2,y2,stroke):
        ET.SubElement(group,"line",x1=str(x1),y1=str(y1),x2=str(x2),y2=str(y2),stroke=stroke)
    def text(x,y,label):
        ET.SubElement(group,"text",x=str(x),y=str(y)).text=label
    def x(c):
        return 58+(c+30)*7.5
    def y(m):
        return 315-m*.053
    text(18,30,"z (km)")
    text(550,343,"°C")
    for km in range(6):
        line(52,y(km*1000),555,y(km*1000),"#d0dbdc")
        text(32,y(km*1000)+5,str(km))
    line(58,y(0),58,y(5000),"#29495b")
    for c in range(-30, 36, 10):
        text(x(c)-8,339,str(c))
    for key,color,label,lx in [("T_median_C","#ac630d","T",410),("Td_median_C","#246b97","Td",485)]:
        points = " ".join(f"{x(float(r[key])):.1f},{y(float(r['z_median_m'])):.1f}" for r in rows)
        style = {"stroke":color,"stroke-width":"3","fill":"none"}
        if key.startswith("Td"):
            style["stroke-dasharray"]="6 4"
        ET.SubElement(group,"polyline",points=points,attrib=style)
        ET.SubElement(group,"line",x1=str(lx-32),x2=str(lx-6),y1="24",y2="24",attrib=style)
        text(lx,30,label)
    ET.ElementTree(root).write(FIGURE, encoding="utf-8",xml_declaration=True)


if __name__ == "__main__":
    if len(sys.argv)>1:
        reduce_sounding(Path(sys.argv[1]))
    draw()
