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


def write_page(out, lang, slug, pages):
    labels = LANGUAGES[lang]
    md = pages[lang][slug]
    body = subprocess.check_output([
        "pandoc", "-f", "gfm+raw_html", "-t", "html5", "--wrap=none",
        "--lua-filter", str(CONFIG / "liens.lua"), str(md)
    ], text=True, env={**os.environ, "COURSE_LANGS": " ".join(LANGUAGES)})
    parsed = PageParser()
    parsed.feed(body)
    titles = [t for tag, _, t in parsed.headings if tag == "h1"]
    if len(titles) != 1:
        raise ValueError(f"{md} doit avoir exactement un titre de niveau 1.")
    page = out / lang / (slug + ".html")
    page.parent.mkdir(parents=True, exist_ok=True)
    nav = []
    for key, label in labels["navigation"].items():
        if key in pages[lang]:
            current = ' aria-current="page"' if key == slug else ""
            url = relative(out / lang / (key + ".html"), page)
            nav.append(f'<a href="{url}"{current}>{escape(label)}</a>')
    editions = []
    alternates = []
    for code, files in pages.items():
        if slug not in files:
            continue
        url = relative(out / code / (slug + ".html"), page)
        name = escape(LANGUAGES[code]["nom"])
        alternates.append(f'<link rel="alternate" hreflang="{code}" href="{url}">')
        editions.append(f'<span lang="{code}">{name}</span>' if code == lang else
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
        nav="".join(nav), languages="".join(editions), alternates="".join(alternates),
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
            write_page(out, code, slug, pages)
    (out / "index.html").write_text('<!doctype html><html lang="fr"><meta charset="utf-8">'
        '<meta http-equiv="refresh" content="0;url=fr/index.html"><title>Météorologie des feux</title>'
        '<a href="fr/index.html">Accéder au cours en français</a></html>')
    (out / ".nojekyll").touch()
    validate(out)
    print(f"{sum(map(len,pages.values()))} pages de cours validées ({', '.join(pages)}).")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        site = Path(temp) / "public"
        site.mkdir()
        build(site)
        target = ROOT / "_site"
        if target.exists():
            shutil.rmtree(target)
        site.rename(target)
