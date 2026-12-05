"""Synchroniser les deux tables du Markdown avec les bulletins et le catalogue français."""
import re
from synoptique.parcours import (
    ROOT,
    BRIEFS,
    CONDITIONS,
    ensemble,
    forecast,
    fr,
    wind_votes,
)


def update():
    page = ROOT / "FR/lire-situation-synoptique.md"
    content = page.read_text()
    catalogue = (ROOT / "FR/phenomenes.md").read_text()
    sections = {}
    for section, table in re.findall(
        r"^### ([^\n]+)\n(.+?)(?=^### |^## |\Z)", catalogue, flags=re.M | re.S
    ):
        matches = re.findall(
            r"assets/pictos/([^.]*)\.svg\) \| \[([^\]]+)\]\(([^)]+)\)", table
        )
        if matches:
            sections[section] = matches
    assert {k for group in sections.values() for k, _, _ in group} == set(CONDITIONS)
    index = {k: slug for group in sections.values() for k, _, slug in group}
    bullets = [
        "| Film · bulletin → validité (Paris) | Cycle AROME (UTC) | Phénomènes à examiner | Prévision à Saumos · vent d’où il vient | Contrôle à effectuer |",
        "|---|---|---|---|---|",
    ]
    for b in BRIEFS:
        h = b.hour
        r = forecast(h)
        icons = " ".join(
            f"[![{label}](../assets/pictos/{key}.svg)]({index[key]})"
            for key, label in zip(b.icons, b.labels)
        )
        names = " · ".join(b.labels)
        link = f'<a id="h{h:02}" data-sequence="h{h:02}" href="../assets/synoptique/lecture.mp4#t=0">00:00</a>'
        bullets.append(
            f"| {link} · **{h:02} → {h+2:02} h** | {r['cycle_UTC'][8:10]}/07 {r['cycle_UTC'][-2:]} h, +{r['echeance_h']} h | {icons}<br>{names} | {fr(r['temperature_2m'])} °C, HR {r['relative_humidity_2m']} %, {r['wind_direction_10m']}° à {fr(r['wind_speed_10m'])} km/h, rafale {fr(r['wind_gusts_10m'])} km/h | {b.test} |"
        )
    matrix = []
    for group, entries in sections.items():
        matrix += [
            "### " + group,
            "",
            "| Phénomène | 00 | 03 | 06 | 09 | 12 | 15 | 18 | 21 | Condition à vérifier |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for key, label, slug in entries:
            reason, secondary = CONDITIONS[key]
            flags = [
                "**P**" if key in b.icons else "C" if b.hour in secondary else "·"
                for b in BRIEFS
            ]
            matrix.append(
                f"| ![](../assets/pictos/{key}.svg) [{label}]({slug}) | "
                + " | ".join(flags)
                + f" | {reason} |"
            )
        matrix.append("")
    counts = [
        "| Validité (Paris) | Minimum < 985 hPa · Nord-Europe | CAPE ≥ 500 J/kg · Gironde | Pluie ≥ 1 mm en 3 h · Gironde | Bascule ≥ 45° en 3 h · Gironde |",
        "|---|---|---|---|---|",
    ]
    for h in range(2, 24, 3):
        n, w, d, p = ensemble(h)
        cells = [
            f"{k}/{total} ({100*k/total:.0f} %)"
            for k, total in ((p, 31), (n, 31), (w, d), (wind_votes(h), 31))
        ]
        counts.append(f"| {h:02} h | " + " | ".join(cells) + " |")
    for tag, lines in [
        ("BULLETINS", bullets),
        ("CATALOGUE", matrix),
        ("FREQUENCES", counts),
    ]:
        start = f"<!-- {tag} -->"
        end = f"<!-- /{tag} -->"
        pattern = re.escape(start) + f"(?:.*?{re.escape(end)})?"
        content, n = re.subn(
            pattern,
            start + "\n\n" + "\n".join(lines) + "\n\n" + end,
            content,
            flags=re.S,
        )
        assert n == 1, tag
    page.write_text(content)


if __name__ == "__main__":
    update()
