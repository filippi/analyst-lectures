"""Diagnostics SHARPpy sur ascensions archivées. Calcul hors ligne, vent d’entrée en m/s."""
import csv
import sys
from datetime import datetime, timezone
import json
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from functools import lru_cache
import numpy as np
from sharppy.sharptab import profile, params, thermo, interp, winds

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from collecte_sondages import distance

OUT = ROOT / "assets/sondages"
FR = ROOT / "FR"
KNOT = 0.51444444
INK, RED, BLUE = "#233e4d", "#ae4330", "#187791"


def scalar(v):
    if np.ma.is_masked(v) or not np.isfinite(v) or v <= -9990:
        return None
    return round(float(v), 2)


def fmt(v, digits=0):
    return "n.d." if v is None else f"{v:.{digits}f}".replace(".", ",")


def get_profile(key, raw=None):
    if raw is None:
        raw = np.genfromtxt(
            OUT / "profils" / (key + ".csv"), delimiter=",", skip_header=1
        )
    clean = raw[np.all(np.isfinite(raw[:, :3]), axis=1)]
    clean = clean[
        (clean[:, 0] > 0)
        & (~np.isfinite(clean[:, 3]) | (clean[:, 3] <= clean[:, 2] + 0.11))
    ]
    clean = clean[np.where(np.isfinite(clean[:, 3]))[0][0] :]
    data = [clean[0]]
    spacing = 40 if len(clean) > 400 else 0
    for row in clean[1:]:
        if row[0] < data[-1][0] and row[1] > data[-1][1] + spacing:
            data.append(row)
    p, z, t, td, dr, sp = np.array(data).T
    # Thermodynamic and wind observations need not be reported at the same levels.
    valid = (
        np.all(np.isfinite(raw[:, [1, 4, 5]]), axis=1)
        & (raw[:, 4] >= 0)
        & (raw[:, 4] <= 360)
        & (raw[:, 5] >= 0)
    )
    wind = raw[valid]
    wz, idx = np.unique(wind[:, 1], return_index=True)
    dr, sp = np.full(len(z), -9999.0), np.full(len(z), -9999.0)
    if len(wz):
        speed = wind[idx, 5] / KNOT
        angle = np.deg2rad(wind[idx, 4])
        u = np.interp(z, wz, -speed * np.sin(angle))
        v = np.interp(z, wz, -speed * np.cos(angle))
        right = np.clip(np.searchsorted(wz, z), 0, len(wz) - 1)
        left = np.maximum(0, right - 1)
        valid = (
            (z >= wz[0])
            & (z <= wz[-1])
            & ((wz[right] - wz[left] <= 1500) | (z == wz[right]))
        )
        dr[valid] = np.degrees(np.arctan2(-u[valid], -v[valid])) % 360
        sp[valid] = np.hypot(u[valid], v[valid])
    return profile.create_profile(
        profile="default",
        pres=p,
        hght=z,
        tmpc=t,
        dwpc=np.where(np.isfinite(td), np.minimum(t, td), -9999),
        wdir=dr,
        wspd=sp,
        missing=-9999,
        strictQC=False,
    )


def compute(prof):
    parcels = {}
    for flag, name in ((1, "SB"), (4, "ML"), (3, "MU")):
        pcl = params.parcelx(prof, flag=flag)
        values = {
            k: scalar(getattr(pcl, k))
            for k in ("bplus", "bminus", "lclhght", "lfchght", "elhght")
        }
        if values["bplus"] is None or values["bplus"] < 1 or values["lfchght"] is None:
            for k in ("bminus", "lfchght", "elhght"):
                values[k] = None
        parcels[name] = values
        if flag == 1:
            surface = pcl
    energy, descend_t, descend_p = params.dcape(prof)
    shear = {}
    windz = np.asarray(prof.hght - prof.hght[prof.sfc])[~np.ma.getmaskarray(prof.u)]
    for km in (1, 3, 6, 8):
        value = None
        # Both endpoints must have measured wind nearby; avoid extrapolated shear.
        if (
            len(windz)
            and windz.min() <= 150
            and windz.max() >= km * 1000
            and min(abs(windz - km * 1000)) < 750
        ):
            ptop = interp.pres(prof, interp.to_msl(prof, km * 1000.0))
            u, v = winds.wind_shear(prof, pbot=prof.pres[prof.sfc], ptop=ptop)
            value = scalar(np.ma.sqrt(u * u + v * v) * KNOT)
        shear[str(km)] = value
    d = dict(
        parcelles=parcels,
        dcape=scalar(energy),
        gradient03=scalar(params.lapse_rate(prof, 0, 3000, pres=False)),
        eau_sol_300=scalar(params.precip_water(prof, ptop=300) * 25.4),
        cisaillement=shear,
        niveaux=len(prof.pres),
        pression_sommet=scalar(prof.pres[-1]),
    )
    d["ecart_sol"] = scalar(prof.tmpc[prof.sfc] - prof.dwpc[prof.sfc])
    d["sommet_humidite"] = scalar(prof.pres[~np.ma.getmaskarray(prof.dwpc)][-1])
    if d["sommet_humidite"] > 300:
        d["eau_sol_300"] = None
    if (
        prof.pres[-1] > 400
    ):  # Ascension fragmentaire : aucune énergie intégrée de colonne
        for parcel in d["parcelles"].values():
            for field in ("bplus", "bminus", "lfchght", "elhght"):
                parcel[field] = None
        d["dcape"] = None
    return d, surface, descend_t, descend_p


@lru_cache(maxsize=1)
def moist_background():
    p = np.geomspace(1000, 130, 55)
    return [
        (p, np.array([thermo.wetlift(1000.0, t, level) for level in p]))
        for t in (0.0, 10.0, 20.0, 30.0)
    ]


def draw(key, meta, prof, metrics, sb, down_t, down_p):
    fig = plt.figure(figsize=(10.2, 8))
    fig.suptitle(
        f"{meta['station']}  ·  {key[:5]}",
        x=0.075,
        y=0.976,
        ha="left",
        fontsize=15,
        color=INK,
    )
    fig.text(
        0.075,
        0.924,
        f"{meta['utc'][:16].replace('T',' ')} UTC  ·  {meta['horloge']}  ·  {meta['archive']}",
        color=INK,
    )
    ax = fig.add_axes([0.08, 0.12, 0.57, 0.75])
    ax.set_yscale("log")
    ymax = min(1050, max(1000, prof.pres[0] + 5))
    ax.set_ylim(ymax, 100)
    ax.set_xlim(-44, 58)

    def skew(temp, p):
        return temp + 36 * np.log(1000.0 / p)

    grid = np.geomspace(ymax, 100, 100)
    for tc in range(-130, 61, 10):
        ax.plot(skew(tc, grid), grid, color="#cbd5da", lw=0.6)
    for theta in range(-40, 171, 10):
        ax.plot(
            skew((theta + 273.15) * (grid / 1000) ** 0.2854 - 273.15, grid),
            grid,
            color="#e1cfb5",
            lw=0.6,
        )
    for pressure, temp in moist_background():
        ax.plot(skew(temp, pressure), pressure, color="#b5cdd1", ls=":", lw=0.7)
    lines = [1000, 925, 850, 700, 600, 500, 400, 300, 250, 200, 150, 100]
    ax.set_yticks(lines, labels=[str(v) for v in lines])
    ax.yaxis.grid(color="#dde2e4", lw=0.7)
    ax.set(xlabel="Température (°C sur l’isobare 1 000 hPa)", ylabel="Pression (hPa)")
    p = prof.pres
    ax.plot(skew(prof.tmpc, p), p, color=RED, lw=1.8, label="Température")
    ax.plot(skew(prof.dwpc, p), p, color=BLUE, lw=1.7, label="Point de rosée")
    a, b = sb.ttrace, sb.ptrace
    ax.plot(skew(a, b), b, color=INK, lw=1.15, ls="--", label="Ascendance SB (Tv)")
    if metrics["dcape"] is None:
        down_t, down_p = [], np.array([])
    ax.plot(
        skew(down_t, down_p),
        down_p,
        color="#835e93",
        lw=1,
        ls=":",
        label="Descente saturée",
    )
    sbm = metrics["parcelles"]["SB"]
    if sbm["lfchght"] is not None:
        ev = interp.vtmp(prof, b)
        positive = (a > ev) & (b <= sb.lfcpres)
        if sbm["elhght"] is not None:
            positive &= b >= sb.elpres
        for mask, color in [(positive, RED), ((a < ev) & (b >= sb.lfcpres), BLUE)]:
            ax.fill_betweenx(
                b,
                skew(ev, b),
                skew(a, b),
                where=mask,
                color=color,
                alpha=0.17,
                interpolate=True,
            )
    for field, height in (("lclpres", "LCL"), ("lfcpres", "LFC"), ("elpres", "EL")):
        level = scalar(getattr(sb, field))
        if height == "EL" and sbm["elhght"] is None:
            continue
        if height != "LCL" and metrics["parcelles"]["SB"]["lfchght"] is None:
            continue
        if level and 100 <= level <= ymax:
            ax.annotate(
                height,
                (0.015, level),
                xycoords=("axes fraction", "data"),
                size=8,
                va="center",
                color=INK,
                bbox=dict(
                    boxstyle="round,pad=.12", facecolor="white", edgecolor="#bacbd2"
                ),
            )
    ax.legend(loc="upper left", fontsize=8, framealpha=0.9)
    hax = fig.add_axes([0.705, 0.58, 0.255, 0.27], aspect="equal")
    u, v = prof.u * KNOT, prof.v * KNOT
    agl = prof.hght - prof.hght[prof.sfc]
    for low, high, color in [
        (0, 1, BLUE),
        (1, 3, "#dfad37"),
        (3, 6, RED),
        (6, 8, "#835e93"),
    ]:
        mask = (agl >= low * 1000) & (agl <= high * 1000)
        hax.plot(
            u[mask],
            v[mask],
            color=color,
            lw=1.5,
            marker=".",
            ms=2,
            label=f"{low}–{high}",
        )
    hax.axhline(0, color="#bbc9cf", lw=0.6)
    hax.axvline(0, color="#bbc9cf", lw=0.6)
    hax.set_title("Hodographe (m/s)", fontsize=10, color=INK)
    hax.set(xlabel="vers l’est", ylabel="vers le nord")
    hax.tick_params(labelsize=8)
    hax.legend(title="km AGL", loc="best", fontsize=6, title_fontsize=7, ncol=2)
    s = metrics["parcelles"]["SB"]
    rows = [
        ("Parcelle de surface", ""),
        ("CAPE / CIN", f"{fmt(s['bplus'])} / {fmt(s['bminus'])} J/kg"),
        ("LCL", fmt(s["lclhght"]) + " m"),
        ("LFC / EL", f"{fmt(s['lfchght'])} / {fmt(s['elhght'])} m"),
        ("Descendance et couche limite", ""),
        ("DCAPE", fmt(metrics["dcape"]) + " J/kg"),
        ("Gradient 0–3 km", fmt(metrics["gradient03"], 1) + " °C/km"),
        ("Eau sol–300 hPa", fmt(metrics["eau_sol_300"], 1) + " mm"),
    ]
    for i, (name, val) in enumerate(rows):
        y = 0.45 - 0.041 * i
        fig.text(
            0.685, y, name, fontsize=9, weight="normal" if val else "bold", color=INK
        )
        fig.text(0.971, y, val, ha="right", fontsize=9, color=INK)
    fig.text(
        0.08,
        0.035,
        "Altitudes au-dessus de la station · SB = parcelle de surface · n.d. = non diagnostiqué · calcul SHARPpy 1.4.0a5",
        size=9,
        color=INK,
    )
    fig.savefig(OUT / "diagrammes" / (key + ".png"), dpi=120)
    plt.close(fig)


def render_profiles(inventory):
    (OUT / "diagrammes").mkdir(exist_ok=True)
    diagnostics = {}
    for key, meta in sorted({m["profil"]: m for m in inventory.values() if m}.items()):
        prof = get_profile(key)
        d, surface, td, pd = compute(prof)
        draw(key, meta, prof, d, surface, td, pd)
        diagnostics[key] = d
        print(key, d["parcelles"]["SB"]["bplus"], flush=True)
    (OUT / "diagnostics.json").write_text(
        json.dumps(diagnostics, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    )
    return diagnostics


QUESTIONS = {
    "passage-depressionnaire": "Situer le sondage par rapport au secteur sec et à la bascule. Les stations successives datent le passage de la limite au feu.",
    "blocage": "Comparer ce profil aux cartes successives de géopotentiel et aux observations de pluie. La persistance ou la rupture du blocage se diagnostique sur plusieurs jours.",
    "revue": "Comparer les vents dans la couche mélangée à l’orientation des sautes documentées sur le terrain.",
    "front-froid": "La direction du vent dans les premiers kilomètres décrit le régime avant le front. Pour dater la bascule qui transforme le flanc en tête, reprendre les mesures de surface.",
    "rafales": "Chercher du vent rapide au-dessus de la couche de surface et examiner le gradient thermique qui conditionne son mélange vers le bas.",
    "inversion": "Lire les couches où la température augmente avec l’altitude, puis comparer leur hauteur aux versants et aux relevés nocturnes d’humidité.",
    "brises": "Comparer le vent des basses couches à l’orientation de la côte ou de la vallée. Une coupe temporelle des stations situe la convergence.",
    "jet": "Rechercher un maximum de vent dans les premières centaines de mètres et comparer aux profils lidar locaux. Un sondage éloigné peut échantillonner une autre vallée.",
    "col": "Rapporter le vent libre à l’axe du passage. Les observations dans le col documentent l’accélération locale.",
    "lateral": "Comparer la direction du vent en altitude à la crête et aux isochrones. La propagation transversale se mesure sur les deux versants.",
    "sortie-pyroconvective": "Comparer le potentiel de refroidissement en descente à l’existence de précipitations et à l’arrivée au sol d’un écoulement divergent.",
    "ressaut": "Chercher une couche stable au-dessus du relief et un vent transversal. Pour placer le ressaut, examiner les coupes d’écoulement et les observations locales.",
    "foehn": "Replacer les couches stables et le vent par rapport à la crête. Les rafales nocturnes en aval demandent des mesures sous le vent.",
    "ravin": "Prendre le vent régional comme condition amont. L’accélération dans le ravin se documente par la géométrie et les positions successives du front.",
    "panache-pyrocu": "Comparer les couches sèches et humides à la hauteur du panache. Le LCL de l’air ambiant est un repère distinct de la base réelle du nuage issu du feu.",
    "virga": "Examiner la profondeur de la couche sèche sous le niveau humide. La DCAPE suppose une descente alimentée en eau. Chercher ensuite virga et divergence au sol.",
    "microburst-humide": "Confronter l’humidité intégrée et le potentiel de descendance aux échos précipitants. Stations et pluviomètres déterminent si vent et pluie atteignent ensemble la surface.",
    "pulsations": "Le profil décrit l’environnement au-dessus du feu. La durée des pulsations et les contacts avec les flammes relèvent des mesures rapides au front.",
    "appel-air": "Comparer le vent ambiant à celui mesuré au voisinage des différents flancs. La convergence correspond à des variations spatiales que le ballon seul ne résout pas.",
    "pyrocumulus": "Rechercher les couches où la température rejoint le point de rosée et la présence d’un verrou au-dessus. Comparer à l’altitude du premier nuage attaché à la colonne.",
    "pyrocb": "Confronter les énergies des trois parcelles à la profondeur nuageuse observée. La source chaude, l’entraînement et le passage en phase glace conditionnent aussi le développement.",
    "fusion-colonnes": "Lire la stabilité et le cisaillement le long des couches traversées par les colonnes. La fusion s’établit par leur évolution conjointe en images.",
    "front-rafales": "Examiner l’altitude de condensation, l’inhibition et le potentiel de descendance. La trajectoire du front de rafales vient du radar et du réseau de surface.",
    "vortex-feu": "L’hodographe décrit le cisaillement ambiant. Chercher ensuite au radar l’apparition et la continuité verticale du couplet de vitesse près de la colonne.",
    "rouleaux-feu": "Lire la direction du vent et la stabilité au-dessus du front. Orienter la coupe perpendiculairement à cet axe puis revenir au film pour identifier les rouleaux.",
    "foudre": "Examiner la profondeur de la couche convective. La décharge et le départ de feu sont deux observations à dater indépendamment.",
    "pluie-mouillante": "L’eau précipitable renseigne sur la vapeur présente dans la colonne. Comparer aux cumuls effectivement reçus sur les lisières et à la croissance ultérieure.",
    "ombrage-fumees": "Comparer le gradient de basses couches au profil thermique dans la vallée enfumée. Le même sondage régional sert aux six complexes. La réponse locale au voile se teste par le rayonnement et les températures des stations.",
    "prevision": "Employer le profil comme contrôle régional pour la simulation. Les écoulements près de la flamme demandent la résolution du relief et du couplage.",
}


def case_page(c, m, d):
    coord = float(c["lat"]), float(c["lon"])
    km = distance(*coord, m["lat"], m["lon"])
    ref = datetime.fromisoformat(c["repere_utc"]).replace(tzinfo=timezone.utc)
    obs = datetime.fromisoformat(m["utc"].replace("Z", "+00:00"))
    minutes = round((ref - obs).total_seconds() / 60)
    p = m["profil"]
    data = d[p]
    sb = data["parcelles"]["SB"]
    fiche = c["fiches"].split()[0]

    def links():
        return " · ".join(
            f"[{(FR/(f+'.md')).read_text().splitlines()[0][2:]}]({f}.md)"
            for f in c["fiches"].split()
        )

    txt = f"""# {c['lieu']} · radiosondage

**{c['sequence'].capitalize()}.** Repère du rejeu le **{ref:%d/%m/%Y à %H h %M} UTC**. Le profil de **{m['station']}** (OMM {m['wmo']}, {m['altitude']:.0f} m d’altitude) est à **{km:.0f} km** du point étudié. Son {m['horloge']} est daté du **{obs:%d/%m à %H h %M} UTC**, soit **{minutes//60} h {minutes%60:02d}** avant le repère.

![Diagramme thermodynamique et hodographe de {m['station']}](../assets/sondages/diagrammes/{p}.png)

## Analyse du profil

"""
    if data["pression_sommet"] > 400:
        txt += f"La montée diffusée s’arrête à **{fmt(data['pression_sommet'])} hPa**, à 2 822 m d’altitude. Son LCL de surface vaut **{fmt(sb['lclhght'])} m** au-dessus de la station. La profondeur observée laisse les énergies intégrées et la convection profonde indéterminées. Le bloc de 13 h 19 UTC correspond au début de la descente du même ballon. [Profil profond de la nuit précédente](sondage-saumos-25-nuit.md) · [Télémétrie du vol](https://history.sondehub.org/launchsites/07510/2026/07/25/310-2-01868.json)\n\n"
    elif sb["bplus"] is None:
        txt += "La CAPE de surface est indéterminée dans ce calcul. Les autres parcelles et les mesures de stabilité ci-dessous complètent la lecture.\n\n"
    elif sb["bplus"] < 1:
        txt += f"La parcelle de surface présente **{fmt(sb['bplus'])} J/kg de CAPE** sur ce profil. Le calcul ne dégage pas de couche exploitable de convection libre pour cette parcelle. La CIN reste indéterminée. "
        ml = data["parcelles"]["MU"]["bplus"]
        if ml is not None and ml >= 1:
            txt += f"Une parcelle plus favorable dans les 300 premiers hPa dispose toutefois de **{fmt(ml)} J/kg**."
        txt += "\n\n"
    else:
        txt += f"La parcelle de surface atteint la saturation à **{fmt(sb['lclhght'])} m** au-dessus de la station. Elle dispose de **{fmt(sb['bplus'])} J/kg de CAPE**"
        if sb["bminus"] is not None:
            txt += f", avec une **CIN de {fmt(sb['bminus'])} J/kg** avant la convection libre"
        txt += ". "
        if sb["elhght"] is None:
            txt += "Le niveau d’équilibre reste indéterminé sur ce profil."
        txt += "\n\n"
    if data["ecart_sol"] is not None and data["gradient03"] is not None:
        txt += f"À la station, la température dépasse le point de rosée de **{fmt(data['ecart_sol'],1)} °C** au premier niveau. Sur les trois premiers kilomètres, la température virtuelle baisse en moyenne de **{fmt(data['gradient03'],1)} °C/km**. "
        if data["dcape"] is not None:
            txt += f"Dans cet environnement, la descente saturée du calcul libère **{fmt(data['dcape'])} J/kg**. Pour en tirer une conséquence au front, il faut localiser des précipitations ou une virga en amont."
        txt += "\n\n"
    txt += QUESTIONS[fiche] + "\n\n"
    if km > 100:
        txt += f"À {km:.0f} km, contrôler le régime de vent, l’altitude et la position des limites de masse d’air entre les deux sites avant de transposer les basses couches.\n\n"
    txt += "| Parcelle | CAPE (J/kg) | CIN (J/kg) | LCL (m) | LFC (m) | Équilibre (m) |\n|---|---:|---:|---:|---:|---:|\n"
    for parcel, label in [
        ("SB", "Surface"),
        ("ML", "Mélangée · 100 hPa"),
        ("MU", "Plus instable · 300 hPa"),
    ]:
        txt += (
            "| "
            + label
            + " | "
            + " | ".join(
                fmt(data["parcelles"][parcel][k])
                for k in ("bplus", "bminus", "lclhght", "lfchght", "elhght")
            )
            + " |\n"
        )
    sh = data["cisaillement"]
    txt += f"""
**Descente et mélange.** DCAPE **{fmt(data['dcape'])} J/kg**. Gradient moyen 0–3 km **{fmt(data['gradient03'],1)} °C/km**. Eau précipitable du sol à 300 hPa **{fmt(data['eau_sol_300'],1)} mm**. Une rafale au sol exige des observations de surface et une source d’air descendant.

| Cisaillement vectoriel | 0–1 km | 0–3 km | 0–6 km | 0–8 km |
|---|---:|---:|---:|---:|
| Module (m/s) | {' | '.join(fmt(sh[k],1) for k in ('1','3','6','8'))} |

Les hauteurs sont relatives au premier niveau mesuré de la station. Le calcul retient {data['niveaux']} niveaux de température, jusqu’à {fmt(data['pression_sommet'])} hPa. Dernier point de rosée exploité à {fmt(data['sommet_humidite'])} hPa. Les valeurs « n.d. » signalent une grandeur non diagnostiquée.

[Bulletin source · {m['archive']}]({m['url']}) · [Niveaux du profil en CSV](../assets/sondages/profils/{p}.csv) · [Diagramme en pleine résolution](../assets/sondages/diagrammes/{p}.png) · [Lecture guidée de l’émagramme](lire-emagramme.md) · [Méthode SHARPpy et autres cas](radiosondages.md)

{links()}
"""
    return "\n".join(line.rstrip() for line in txt.splitlines()) + "\n", km, minutes


def saumos_comparison(meta):
    key = meta["profil"]
    raw = np.genfromtxt(OUT / "profils" / (key + ".csv"), delimiter=",", skip_header=1)
    p, z, temp, rh, u, v, _, _ = np.genfromtxt(
        OUT / "saumos-telemetrie.csv", delimiter=",", skip_header=1
    ).T
    # Dernier niveau officiel saturé. Interpolation HR en log(p) dans la lacune.
    xp = np.r_[raw[-1, 0], p]
    hh = np.r_[100.0, rh]
    known = np.isfinite(hh)
    central = np.interp(np.log(p), np.log(xp[known])[::-1], hh[known][::-1])
    out = []
    for label, fill in (
        ("Interpolation en log(p)", central),
        ("HR de 40 %", 40.0),
        ("HR de 100 %", 100.0),
    ):
        humidity = np.where(np.isfinite(rh), rh, fill)
        gamma = np.log(humidity / 100) + 17.67 * temp / (243.5 + temp)
        td = 243.5 * gamma / (17.67 - gamma)
        extra = np.column_stack(
            (p, z, temp, td, np.degrees(np.arctan2(-u, -v)) % 360, np.hypot(u, v))
        )
        prof = get_profile(key, np.vstack([raw, extra]))
        d, sb, dt, dp = compute(prof)
        if not out:
            draw(
                key + "-telemetrie",
                dict(meta, archive="Météo-France + SondeHub · HR interpolée"),
                prof,
                d,
                sb,
                dt,
                dp,
            )
        a = d["parcelles"]["SB"]
        out.append(
            f"| {label} | {fmt(a['bplus'])} | {fmt(a['bminus'])} | {fmt(d['dcape'])} |"
        )
    return (
        """## Même ballon · montée prolongée par télémétrie

Les trames publiques de la sonde M20 **310-2-01868** permettent de prolonger la montée officielle au-dessus de 2 822 m. Les relais d’une même trame sont regroupés puis les mesures sont résumées par médiane dans des tranches de 10 hPa, jusqu’à environ 170 hPa. Dans la lacune d’humidité entre environ 2,8 et 4,1 km, le diagramme utilise une HR interpolée en logarithme de pression. La sensibilité ci-dessous porte uniquement sur cette lacune. Les hauteurs passent de l’altitude géopotentielle de Météo-France à l’altitude GPS en télémétrie.

![Même montée complétée par télémétrie ; humidité interpolée dans la lacune](../assets/sondages/diagrammes/"""
        + key
        + """-telemetrie.png)

| Hypothèse d’humidité dans la lacune | CAPE de surface (J/kg) | CIN de surface (J/kg) | DCAPE (J/kg) |
|---|---:|---:|---:|
"""
        + "\n".join(out)
        + """

Ce test montre la part du diagnostic qui dépend de l’humidité supposée. Les trois lignes décrivent la même ascension. [Trames SondeHub](https://history.sondehub.org/serial/310-2-01868.json.gz) · [Données de la partie haute et nombre de trames](../assets/sondages/saumos-telemetrie.csv) · [Réduction des trames](https://github.com/filippi/analyst-lectures/blob/main/scripts/telemetrie_saumos.py)

"""
    )


def write_pages(inventory, metrics):
    cases = list(csv.DictReader((OUT / "cas.csv").open(), delimiter=";"))
    items = []
    for c in cases:
        m = inventory[c["id"]]
        if not m:
            raise ValueError(f"Documenter le profil manquant pour {c['id']}")
        page, km, dt = case_page(c, m, metrics)
        if c["id"] == "saumos-25":
            page = page.replace(
                "[Bulletin source", saumos_comparison(m) + "[Bulletin source", 1
            )
        (FR / ("sondage-" + c["id"] + ".md")).write_text(page)
        items.append(
            (
                c["lieu"],
                f"| [{c['lieu']}](sondage-{c['id']}.md) | {c['repere_utc'][:10]} | {m['station']} | {km:.0f} | {dt//60} h {dt%60:02d} |",
            )
        )
    path = FR / "radiosondages.md"
    intro = path.read_text().split("## Profils par cas")[0].rstrip()
    table = "\n".join(line for _, line in sorted(items))
    path.write_text(
        f"{intro}\n\n## Profils par cas\n\n{len(cases)} séquences, {len(metrics)} ascensions distinctes.\n\n| Cas | Date du repère (UTC) | Station | Distance (km) | Délai |\n|---|---|---|---:|---:|\n{table}\n"
    )


if __name__ == "__main__":
    inventory = json.loads((OUT / "inventaire.json").read_text())
    write_pages(inventory, render_profiles(inventory))
