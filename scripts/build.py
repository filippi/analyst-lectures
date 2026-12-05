"""Construit un site statique à partir des éditions Markdown présentes."""
import json
import os
import shutil
import subprocess
import tempfile
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from string import Template
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "site"
LANGUAGES = json.loads((CONFIG / "langues.json").read_text())
TEMPLATE = Template((CONFIG / "page.html").read_text())


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.headings = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.add(values["id"])
        self.links.extend(values[k] for k in ("href", "src", "poster") if values.get(k))
        if tag in ("h1", "h2", "h3"):
            self.current = [tag, values.get("id", ""), ""]

    def handle_data(self, data):
        if self.current:
            self.current[2] += data

    def handle_endtag(self, tag):
        if self.current and tag == self.current[0]:
            self.headings.append(self.current)
            self.current = None


def relative(file, page):
    return os.path.relpath(file, page.parent)


DOCS_NAV = {"index": "Around the world", "training": "Courses", "diagnostics": "Diagnostics",
            "lectures": "Lectures and labs", "quest": "Analyst quest"}


def write_page(out, section, slug, files, editions):
    shared = section == "documentation"
    lang = "en" if shared else section
    labels = LANGUAGES[lang]
    md = files[slug]
    body = subprocess.check_output([
        "pandoc", "-f", "gfm+raw_html", "-t", "html5", "--wrap=none",
        "--lua-filter", str(CONFIG / "liens.lua"), str(md)
    ], text=True, env={**os.environ, "COURSE_LANGS": " ".join(LANGUAGES)})
    parsed = PageParser()
    parsed.feed(body)
    titles = [t for tag, _, t in parsed.headings if tag == "h1"]
    if len(titles) != 1:
        raise ValueError(f"{md} doit avoir exactement un titre de niveau 1.")
    page = out / section / (slug + ".html")
    page.parent.mkdir(parents=True, exist_ok=True)
    nav = []
    if shared:
        nav.append('<a href="../en/documentation.html">Documentation</a>')
    for key, label in (DOCS_NAV if shared else labels["navigation"]).items():
        if key in files:
            current = ' aria-current="page"' if key == slug else ""
            url = relative(out / section / (key + ".html"), page)
            nav.append(f'<a href="{url}"{current}>{escape(label)}</a>')
    switches = ['<span>Course editions</span>'] if shared else []
    alternates = []
    for code, chapters in editions.items():
        target = "documentation" if shared else slug
        if target not in chapters:
            continue
        url = relative(out / code / (target + ".html"), page)
        name = escape(LANGUAGES[code]["nom"])
        if not shared:
            alternates.append(f'<link rel="alternate" hreflang="{code}" href="{url}">')
        switches.append(f'<span lang="{code}">{name}</span>' if code == lang and not shared else
                        f'<a lang="{code}" hreflang="{code}" href="{url}">{name}</a>')
    rail = ""
    if slug != "index":
        anchors = [f'<a href="#{escape(key)}">{escape(text)}</a>'
                   for tag, key, text in parsed.headings if key and tag in ("h2","h3")]
        if anchors:
            rail = '<aside><strong>'+escape(labels["sommaire"])+'</strong>'+''.join(anchors)+'</aside>'
    # Enveloppe accessible au défilement pour les tableaux larges.
    body = body.replace("<table>", '<div class="table-wrap" tabindex="0"><table>').replace("</table>", "</table></div>")
    page.write_text(TEMPLATE.substitute(
        lang=lang, title=escape(titles[0]), course=escape(labels["cours"]),
        base=relative(out,page), home=relative(out/lang/"index.html", page),
        page_class=("home" if slug=="index" else "lesson") + (" with-rail" if rail else ""),
        skip=escape(labels["contenu"]), source_label=escape(labels["sources"]),
        nav="".join(nav), languages="".join(switches), alternates="".join(alternates),
        rail=rail, body=body))


def validate(out):
    documents = {}
    for page in out.rglob("*.html"):
        data = PageParser()
        data.feed(page.read_text())
        documents[page] = data
    for page, data in documents.items():
        for link in data.links:
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc:
                continue
            target = (page.parent / unquote(parsed.path)).resolve() if parsed.path else page
            if target.is_dir():
                target /= "index.html"
            if not target.is_file() or not target.is_relative_to(out):
                raise ValueError(f"{page.name} → cible introuvable : {link}")
            if parsed.fragment and target in documents and unquote(parsed.fragment) not in documents[target].ids:
                raise ValueError(f"{page.name} → ancre introuvable : {link}")


def build(out):
    shutil.copytree(ROOT / "assets", out / "assets")
    shutil.copy2(ROOT / "references.bib", out)
    pages = {}
    for code in LANGUAGES:
        source = ROOT / code.upper()
        files = {f.relative_to(source).with_suffix("").as_posix(): f for f in source.rglob("*.md")}
        if files:
            if "index" not in files:
                raise ValueError(f"Accueil manquant : {source}/index.md")
            pages[code] = files
    if "fr" not in pages:
        raise ValueError("Édition française manquante.")
    for code, files in pages.items():
        for slug in files:
            write_page(out, code, slug, files, pages)
    guide = {p.stem: p for p in (ROOT / "documentation").glob("*.md")}
    for slug in guide:
        write_page(out, "documentation", slug, guide, pages)
    # Préserver les anciens liens vers le guide et les ancres partagées.
    for slug in DOCS_NAV.keys() - {"index"}:
        target = f"../documentation/{slug}.html"
        (out / "en" / f"{slug}.html").write_text(
            '<!doctype html><html lang="en"><meta charset="utf-8"><title>Documentation</title>'
            f'<link rel="canonical" href="{target}">'
            f'<script>location.replace("{target}"+location.search+location.hash)</script>'
            f'<meta http-equiv="refresh" content="0;url={target}">'
            f'<a href="{target}">Open the resource guide</a></html>')
    (out / "index.html").write_text('<!doctype html><html lang="fr"><meta charset="utf-8">'
        '<meta http-equiv="refresh" content="0;url=fr/index.html"><title>Météorologie des feux</title>'
        '<a href="fr/index.html">Accéder au cours en français</a></html>')
    (out / ".nojekyll").touch()
    validate(out)
    print(f"{sum(map(len,pages.values()))} pages de cours et {len(guide)} pages de documentation validées ({', '.join(pages)}).")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        site = Path(temp) / "public"
        site.mkdir()
        build(site)
        target = ROOT / "_site"
        if target.exists():
            shutil.rmtree(target)
        site.rename(target)
