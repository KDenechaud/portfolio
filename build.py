#!/usr/bin/env python3
"""
Assemble les pages HTML du portfolio à partir d'un gabarit commun.
Usage : python build.py
Sortie : fichiers .html à la racine et dans realisations/ (HTML pur, sans dépendance).
"""
from pathlib import Path

ROOT = Path(__file__).parent
PAGES_DIR = ROOT / "pages"

NAV = [
    ("index.html", "Accueil"),
    ("parcours.html", "Parcours"),
    ("realisations.html", "Réalisations"),
    ("competences.html", "Compétences"),
    ("veille.html", "Veille technologique"),
    ("projet.html", "Projet professionnel"),
    ("contact.html", "Contact"),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Kilian Denechaud</title>
<meta name="description" content="{description}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
<a class="skip" href="#content">Aller au contenu</a>
<div class="layout">
  <aside class="sidebar">
    <div class="topbar"><button class="burger" id="burger" aria-expanded="false" aria-controls="nav">Menu</button></div>
    <a class="brand" href="{prefix}index.html">
      <span class="brand-name"><span class="brand-mark"></span>Kilian Denechaud</span>
      <span class="brand-sub">BTS SIO SLAM · Portfolio E5</span>
    </a>
    <nav class="nav" id="nav" aria-label="Navigation principale">
{nav}
    </nav>
    <div class="sidebar-foot">
      Alternant chez SCC France<br>
      <a href="{prefix}mentions-legales.html">Mentions légales</a>
    </div>
  </aside>
  <main class="main" id="content">
    <div class="page">
{body}
      <footer class="footer">© 2026 Kilian Denechaud · Portfolio réalisé en HTML/CSS, hébergé sur GitHub Pages.</footer>
    </div>
  </main>
</div>
<script src="{prefix}assets/nav.js"></script>
</body>
</html>
"""


DIAGRAMS_DIR = PAGES_DIR / "_diagrams"


def inject_diagrams(body: str) -> str:
    """Remplace {{diagram:nom}} par le contenu de pages/_diagrams/nom.html"""
    import re
    def repl(m):
        f = DIAGRAMS_DIR / f"{m.group(1)}.html"
        return f.read_text(encoding="utf-8").strip() if f.exists() else m.group(0)
    return re.sub(r"\{\{diagram:([a-z0-9-]+)\}\}", repl, body)


def build(src: Path, out: Path, prefix: str, active: str):
    raw = src.read_text(encoding="utf-8")
    head, body = raw.split("\n---\n", 1)
    body = inject_diagrams(body)
    meta = dict(line.split(":", 1) for line in head.strip().splitlines())
    nav = "\n".join(
        f'      <a href="{prefix}{href}"{" class=\"active\"" if href == active else ""}>{label}</a>'
        for href, label in NAV
    )
    out.write_text(
        TEMPLATE.format(
            title=meta["title"].strip(),
            description=meta["description"].strip(),
            prefix=prefix,
            nav=nav,
            body=body.strip(),
        ),
        encoding="utf-8",
    )
    print("✓", out.relative_to(ROOT))


for src in sorted(p for p in PAGES_DIR.glob("*.html")):
    build(src, ROOT / src.name, "", src.name)
for src in sorted((PAGES_DIR / "realisations").glob("*.html")):
    build(src, ROOT / "realisations" / src.name, "../", "realisations.html")
(ROOT / "realisations" / "neodesk").mkdir(exist_ok=True)
for src in sorted((PAGES_DIR / "realisations" / "neodesk").glob("*.html")):
    build(src, ROOT / "realisations" / "neodesk" / src.name, "../../", "realisations.html")
