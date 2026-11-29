# -*- coding: utf-8 -*-
"""Génère toutes les pages à partir de content.py, puis vérifie les liens internes.

    python build.py
"""
import re
import sys
from html import escape
from pathlib import Path

from content import *

ROOT = Path(__file__).parent
LANGS = ("fr", "en")
HOME = {"fr": "index_fr.html", "en": "index.html"}
EXP = {"fr": "stage_fr.html", "en": "stage_en.html"}
DIR = {"fr": "projets", "en": "projects"}

UI = {
    "skip": ("Aller au contenu", "Skip to content"),
    "menu": ("Menu", "Menu"),
    "close": ("Fermer", "Close"),
    "home": ("Accueil", "Home"),
    "projects": ("Projets", "Projects"),
    "path": ("Parcours", "Background"),
    "about": ("À propos", "About"),
    "contact": ("Contact", "Contact"),
    "dark": ("Mode sombre", "Dark mode"),
    "nav": ("Navigation du site", "Site navigation"),
    "see": ("Voir les projets", "See the projects"),
    "cv": ("CV en PDF", "Résumé (PDF)"),
    "featured": ("À la une", "Featured"),
    "all": ("Tous", "All"),
    "filter": ("Filtrer les projets", "Filter projects"),
    "genre": ("Genre", "Genre"),
    "all_genres": ("Tous les genres", "All genres"),
    "sort": ("Trier par", "Sort by"),
    "sort_cat": ("Catégorie", "Category"),
    "sort_recent": ("Plus récents", "Newest"),
    "sort_old": ("Plus anciens", "Oldest"),
    "sort_name": ("Nom (A–Z)", "Name (A–Z)"),
    "shown": ("Projets affichés :", "Projects shown:"),
    "none": ("Aucun projet pour ce choix.", "No project matches."),
    "reset": ("Tout afficher", "Show all"),
    "open": ("Voir le projet", "View project"),
    "skills": ("Ce que j'utilise", "What I use"),
    "spoken": ("Langues parlées", "Spoken languages"),
    "education": ("Études", "Education"),
    "experience": ("Expérience", "Experience"),
    "hello": ("Un projet, une question, une offre ?", "A project, a question, an offer?"),
    "back": ("Tous les projets", "All projects"),
    "gallery": ("En images", "Screenshots"),
    "video": ("En vidéo", "On video"),
    "play": ("Lire la vidéo", "Play video"),
    "loop": ("Aperçu animé", "Animated preview"),
    "date": ("Date", "Date"),
    "published": ("Vidéo publiée le", "Video published on"),
    "prev": ("Projet précédent", "Previous project"),
    "next": ("Projet suivant", "Next project"),
    "letter": ("Lettre de recommandation (PDF)", "Recommendation letter (PDF, in French)"),
    "slide_prev": ("Image précédente", "Previous slide"),
    "slide_next": ("Image suivante", "Next slide"),
    "pause": ("Pause", "Pause"),
    "resume": ("Lecture", "Play"),
    "reel": ("Images de jeu d'Aethra", "Aethra gameplay footage"),
}


def tr(value, lang):
    text = value[LANGS.index(lang)] if isinstance(value, tuple) else value
    return re.sub(r" (?=[:;?!»])|(?<=«) |(?<=Lyon) (?=2)|(?<=Gamagora,) ", " ", text)


def e(value, lang="fr"):
    return escape(tr(value, lang))


def src(name, up=""):
    return name if name.startswith("https:") else f"{up}media/{name}.webp"


def ext(url, label, cls="link"):
    return f'<a class="{cls}" href="{escape(url)}" target="_blank" rel="noopener">{label} <span aria-hidden="true">↗</span></a>'


MONTHS = {
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
    "en": "January February March April May June July August September October November December".split(),
}


def long_date(iso, lang):
    year, month, day = (int(x) for x in iso.split("-"))
    name = MONTHS[lang][month - 1]
    if lang == "en":
        return f"{day} {name} {year}"
    return f"{'1er' if day == 1 else day} {name} {year}"


def category_name(key):
    return next(name for k, name, _ in CATEGORIES if k == key)


def tint(slug):
    return f'style="--c:{COLORS[slug]}"'


def picture(p, lang, up="", attrs='loading="lazy"'):
    """Image du projet, ou son nom en grand quand il n'y a pas d'image."""
    if p["cover"]:
        return f'<img src="{src(p["cover"], up)}" alt="" {attrs} decoding="async">'
    return f'<span class="nocover" aria-hidden="true">{e(p["title"], lang)}</span>'


def flow(slides, label, lang, kind, autoplay=False):
    """Carrousel en éventail. Sans JavaScript : simple défilement horizontal.

    slides : (couleur ou None, contenu HTML).
    """
    t = lambda k: e(UI[k], lang)
    items = "".join(
        f'<div class="slide"{f' style="--c:{c}"' if c else ""} role="group" aria-roledescription="slide" '
        f'aria-label="{i} / {len(slides)}">{s}</div>'
        for i, (c, s) in enumerate(slides, 1))
    pause = (f'<button type="button" class="pause" data-pause="{t("pause")}" data-resume="{t("resume")}">'
             f'{t("pause")}</button>') if autoplay else ""
    auto = " data-autoplay" if autoplay else ""
    return f"""<div class="flow {kind}" role="region" aria-roledescription="carousel" aria-label="{label}"{auto}>
  <div class="deck">{items}</div>
  <div class="controls" hidden>
    <button type="button" class="prev" aria-label="{t("slide_prev")}">←</button>
    <div class="segments"></div>
    <button type="button" class="next" aria-label="{t("slide_next")}">→</button>
    {pause}
  </div>
</div>"""


def page(lang, path, other_path, title, description, body, depth=0, image="aethra-camp", mark=True):
    up = "../" * depth
    other = "en" if lang == "fr" else "fr"
    t = lambda k: e(UI[k], lang)
    home = up + HOME[lang]
    links = [(home, t("home")), (f"{home}#projects", t("projects")), (up + EXP[lang], t("path")),
             (f"{home}#about", t("about")), ("#contact", t("contact"))]
    items = "".join(f'<li style="--i:{i}"><a href="{href}">{label}</a></li>' for i, (href, label) in enumerate(links))
    switch_label = "Switch to English" if other == "en" else "Passer en français"
    flags = f"""<a class="switch lang-{lang}" href="{up}{other_path}" hreflang="{other}" lang="{other}" aria-label="{switch_label}" title="{switch_label}">
      <span class="knob"></span>
      <span><img src="{up}media/flag-fr.png" alt="" width="24" height="16"></span>
      <span><img src="{up}media/flag-en.png" alt="" width="24" height="16"></span>
    </a>"""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{src(image, SITE)}">
<meta property="og:type" content="website">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{path}">
<link rel="alternate" hreflang="{other}" href="{SITE}{other_path}">
<link rel="icon" href="{up}favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Atkinson+Hyperlegible:wght@400;700&display=swap">
<link rel="stylesheet" href="{up}styles.css">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<script src="{up}script.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{t("skip")}</a>
{f'<a class="mark" href="{home}">Steven Grenier</a>' if mark else ""}
<div class="dock">
  {flags}
  <a class="menu-open" href="#contact" role="button" aria-controls="menu">{t("menu")}<span class="burger" aria-hidden="true"></span></a>
</div>
<dialog id="menu" aria-label="{t("nav")}">
  <button type="button" class="menu-close">{t("close")}<span aria-hidden="true"> ✕</span></button>
  <nav aria-label="{t("nav")}"><ul class="menu-links">{items}</ul></nav>
  <div class="menu-side">
    <button type="button" class="theme" aria-pressed="false">{t("dark")}<span class="lever" aria-hidden="true"></span></button>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    {ext(GITHUB, "GitHub")}
    {ext(LINKEDIN, "LinkedIn")}
  </div>
</dialog>
<main id="main">
{body}
</main>
<footer id="contact">
  <p class="hello">{t("hello")}</p>
  <a class="mail" href="mailto:{EMAIL}">{EMAIL.replace("@", "<wbr>@")}</a>
  <nav aria-label="{t("nav")}">
    <a href="{home}">{t("home")}</a>
    <a href="{home}#projects">{t("projects")}</a>
    <a href="{up}{EXP[lang]}">{t("path")}</a>
    {ext(GITHUB, "GitHub")}
    {ext(LINKEDIN, "LinkedIn")}
  </nav>
</footer>
</body>
</html>
"""


def home(lang):
    t = lambda k: e(UI[k], lang)
    by_slug = {p["slug"]: p for p in PROJECTS}

    slides = []
    for slug, image in FEATURED:
        p = by_slug[slug]
        slides.append((COLORS[slug], f"""<a class="show" href="{DIR[lang]}/{slug}.html" draggable="false">
  <span class="shot"><img src="{src(image)}" alt="" loading="lazy" decoding="async" draggable="false"></span>
  <span class="caption"><strong>{e(p['title'], lang)}</strong><small>{e(DATES[slug], lang)}</small><span>{e(p['tagline'], lang)}</span></span>
</a>"""))

    filters = [f'<a href="#projects" data-cat="" aria-current="true">{t("all")} <sup>{len(PROJECTS)}</sup></a>']
    tiles = []
    for key, name, _ in CATEGORIES:
        items = [p for p in PROJECTS if p["cat"] == key]
        filters.append(f'<a href="#{key}" data-cat="{key}">{e(name, lang)} <sup>{len(items)}</sup></a>')
        for i, p in enumerate(items):
            anchor = f' id="{key}"' if i == 0 else ""
            slug = p["slug"]
            tiles.append(f"""<li{anchor} data-cat="{key}" data-genre="{e(GENRES[slug], lang)}" data-date="{SORT_DATES[slug]}" data-name="{e(p['title'], lang)}" {tint(slug)}><a href="{DIR[lang]}/{slug}.html">
  <span class="tile-img">{picture(p, lang)}</span>
  <span class="tile-body">
    <span class="tile-cat">{e(name, lang)} · {e(GENRES[slug], lang)}</span>
    <strong>{e(p['title'], lang)}</strong>
    <span class="tile-line">{e(p['tagline'], lang)}</span>
    <span class="tile-date">{e(DATES[p['slug']], lang)}</span>
  </span>
</a></li>""")

    def tag(icon, text):
        return f'<li><span class="ico"><img src="{icon}" alt="" width="24" height="24" loading="lazy"></span>{text}</li>'

    rows = [(name, [tag(f"{DEVICON}/{ICONS[s]}.svg", escape(s)) for s in items]) for name, items in SKILLS]
    rows.append((UI["spoken"], [tag(f"media/{flag}", e(s, lang)) for flag, s in zip(SPOKEN_FLAGS, SPOKEN)]))
    genres = "".join(f"<option>{escape(g)}</option>"
                     for g in sorted({tr(GENRES[p["slug"]], lang) for p in PROJECTS}))
    skills = "".join(
        f'<div><dt>{e(name, lang)}</dt><dd><ul>{"".join(items)}</ul></dd></div>' for name, items in rows)
    about = "".join(f"<p>{e(a, lang)}</p>" for a in ABOUT)
    body = f"""<section class="hero">
  <video class="hero-video" muted loop playsinline preload="none" poster="media/reel.webp" data-src="media/reel.mp4" data-src-mobile="media/reel-mobile.mp4" aria-hidden="true"></video>
  <div class="hero-text">
    <h1>Steven Grenier</h1>
    <p class="lead">{e(PITCH, lang)}</p>
    <p class="role">{e(ROLE, lang)}</p>
    <p class="hero-links">
      <a class="btn primary" href="#projects">{t("see")}</a>
      <a class="btn" href="CV/CV_{lang}.pdf" target="_blank" rel="noopener">{t("cv")}</a>
      {ext(GITHUB, "GitHub", "btn")}
      <button type="button" class="reel-toggle btn" data-pause="{t("pause")}" data-resume="{t("resume")}" data-label="{t("reel")}" hidden>{t("pause")}</button>
    </p>
  </div>
</section>
<section class="featured" aria-labelledby="h-featured">
  <h2 id="h-featured">{t("featured")}</h2>
  {flow(slides, t("featured"), lang, "stage", autoplay=True)}
</section>
<section id="projects" class="projects" aria-labelledby="h-projects">
  <h2 id="h-projects">{t("projects")}</h2>
  <nav class="filters" aria-label="{t("filter")}">{"".join(filters)}</nav>
  <div class="sorting" hidden>
    <label>{t("genre")}
      <select id="genre"><option value="">{t("all_genres")}</option>{genres}</select>
    </label>
    <label>{t("sort")}
      <select id="sort">
        <option value="">{t("sort_cat")}</option>
        <option value="recent">{t("sort_recent")}</option>
        <option value="old">{t("sort_old")}</option>
        <option value="name">{t("sort_name")}</option>
      </select>
    </label>
    <p class="shown" aria-live="polite">{t("shown")} <strong>{len(PROJECTS)}</strong></p>
  </div>
  <ul class="tiles">{"".join(tiles)}</ul>
  <p class="none" hidden>{t("none")} <button type="button" class="btn">{t("reset")}</button></p>
</section>
<section id="about" class="about" aria-labelledby="h-about">
  <h2 id="h-about">{t("about")}</h2>
  <div class="about-text">{about}</div>
  <blockquote>{e(QUOTE, lang)}</blockquote>
  <h2>{t("skills")}</h2>
  <dl class="skills">{skills}</dl>
  <p><a class="btn" href="{EXP[lang]}">{t("path")} <span aria-hidden="true">→</span></a></p>
</section>"""
    other = "en" if lang == "fr" else "fr"
    return page(lang, HOME[lang], HOME[other], "Steven Grenier | Portfolio",
                f"{tr(ROLE, lang)}. {tr(PITCH, lang)}", body, mark=False)


def experience(lang):
    t = lambda k: e(UI[k], lang)
    done = "".join(f"<div><h3>{e(a, lang)}</h3><p>{e(b, lang)}</p></div>" for a, b in JOB["done"])
    edu = "".join(
        f'<li><span class="when">{y}</span><div><strong>{e(d, lang)}</strong><span>{escape(school)}</span></div></li>'
        for y, d, school in EDUCATION)
    body = f"""<header class="title-block">
  <h1>{t("path")}</h1>
  <p>{e(ROLE, lang)}</p>
</header>
<article class="sheet">
  <section class="chapter">
    <h2>{t("experience")}</h2>
    <div>
      <p class="job"><strong>{e(JOB["title"], lang)}</strong> · {ext(JOB["url"], JOB["place"])} · {JOB["years"]}</p>
      <p>{e(JOB["intro"], lang)}</p>
      <div class="specs">{done}</div>
      <p class="hero-links"><a class="link" href="recommendation/Lettre_Live_vendor.pdf" target="_blank" rel="noopener">{t("letter")}</a>
      <a class="link" href="CV/CV_{lang}.pdf" target="_blank" rel="noopener">{t("cv")}</a></p>
    </div>
  </section>
  <section class="chapter">
    <h2>{t("education")}</h2>
    <ol class="timeline">{edu}</ol>
  </section>
</article>"""
    other = "en" if lang == "fr" else "fr"
    return page(lang, EXP[lang], EXP[other], f"{tr(UI['path'], lang)} | Steven Grenier",
                tr(JOB["intro"], lang), body)


def youtube(p, lang):
    vid, shape, poster = p["youtube"]
    title = e(p["title"], lang)
    url = f"https://youtube.com/shorts/{vid}" if shape == "short" else f"https://youtu.be/{vid}"
    published = long_date(VIDEO_DATES[vid], lang)
    return f"""<figure class="video {shape}"><a class="yt {shape}" href="{url}" target="_blank" rel="noopener" data-id="{vid}" data-title="{title}">
  <img src="{src(poster, "../")}" alt="" loading="lazy" decoding="async">
  <span class="play"><span aria-hidden="true">▶ </span>{e(UI["play"], lang)}<span class="sr">: {title}</span></span>
</a><figcaption>{e(UI["published"], lang)} <time datetime="{VIDEO_DATES[vid]}">{published}</time></figcaption></figure>"""


def project(i, lang):
    p = PROJECTS[i]
    t = lambda k: e(UI[k], lang)
    title = e(p["title"], lang)
    links = "".join(ext(url, e(label, lang), "btn") for label, url in p.get("links", []))
    tags = " · ".join(escape(x) for x in p["tags"])

    media = []
    if p.get("youtube"):
        media.append(youtube(p, lang))
    if p.get("video"):
        v = p["video"]
        media.append(f"""<figure><video controls muted loop playsinline preload="none" poster="../media/{v}.webp" aria-label="{t("loop")} : {title}">
  <source src="../media/{v}.mp4" type="video/mp4"></video><figcaption>{t("loop")}</figcaption></figure>""")
    if not media and p["cover"] and not p.get("gallery"):
        media.append(f'<figure><img src="{src(p["cover"], "../")}" alt="{title}"></figure>')
    media_html = f'<div class="media">{"".join(media)}</div>' if media else ""

    chapters = []
    for head, blocks in p["sections"]:
        html = []
        for block in blocks:
            if isinstance(block, list):
                html.append('<ul class="ruled">' + "".join(f"<li>{e(x, lang)}</li>" for x in block) + "</ul>")
            else:
                html.append(f"<p>{e(block, lang)}</p>")
        chapters.append(f'<section class="chapter"><h2>{e(head, lang)}</h2>{"".join(html)}</section>')

    facts = list(p["facts"])
    facts.insert(0, (UI["date"], DATES[p["slug"]]))
    facts_html = "".join(f"<div><dt>{e(a, lang)}</dt><dd>{e(b, lang)}</dd></div>" for a, b in facts)

    gallery = ""
    if p.get("gallery"):
        figs = [
            f'<figure><a class="show" href="../media/{img}.webp" draggable="false"><span class="shot"><img src="../media/{img}.webp" alt="{e(cap, lang)}" loading="lazy" decoding="async" draggable="false"></span></a>'
            f'<figcaption class="caption">{e(cap, lang)}</figcaption></figure>' for img, cap in p["gallery"]]
        inner = (flow([(None, f) for f in figs], t("gallery"), lang, "shots") if len(figs) > 1
                 else f'<div class="solo">{figs[0]}</div>')
        gallery = f'<section class="gallery"><h2>{t("gallery")}</h2>{inner}</section>'

    prev, nxt = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    body = f"""<article {tint(p['slug'])}>
<header class="head">
  <p class="crumb"><a href="../{HOME[lang]}#projects">← {t("back")}</a><span aria-hidden="true">/</span><a href="../{HOME[lang]}#{p['cat']}">{e(category_name(p['cat']), lang)}</a></p>
  <h1>{title}</h1>
  <p class="lead">{e(p['tagline'], lang)}</p>
  <p class="stack"><strong>{e(DATES[p['slug']], lang)}</strong> · {tags}</p>
  {f'<p class="actions">{links}</p>' if links else ''}
</header>
{media_html}
<div class="layout">
  <div class="story">{"".join(chapters)}</div>
  <aside><dl class="facts">{facts_html}</dl></aside>
</div>
{gallery}
<nav class="pager" aria-label="{t("projects")}">
  <a href="{prev['slug']}.html"><span>← {t("prev")}</span><strong>{e(prev['title'], lang)}</strong></a>
  <a class="next" href="{nxt['slug']}.html"><span>{t("next")} →</span><strong>{e(nxt['title'], lang)}</strong></a>
</nav>
</article>"""
    other = "en" if lang == "fr" else "fr"
    return page(lang, f"{DIR[lang]}/{p['slug']}.html", f"{DIR[other]}/{p['slug']}.html",
                f"{tr(p['title'], lang)} | Steven Grenier", tr(p["tagline"], lang), body,
                depth=1, image=p["cover"] or "aethra-camp")


def check(pages):
    """Chaque lien ou fichier local cité doit exister, ancres comprises."""
    ids = {path: set(re.findall(r'\bid="([^"]+)"', html)) for path, html in pages.items()}
    bad = []
    for path, html in pages.items():
        for ref in re.findall(r'(?:href|src|data-src|data-src-mobile|poster)="([^"]+)"', html):
            if re.match(r"(https?:|mailto:|data:)", ref):
                continue
            file, _, anchor = ref.partition("#")
            target = (ROOT / path).parent / file if file else ROOT / path
            key = target.resolve().relative_to(ROOT.resolve()).as_posix()
            if not target.is_file():
                bad.append(f"{path}: fichier manquant {ref}")
            elif anchor and anchor not in ids.get(key, ()):
                bad.append(f"{path}: ancre manquante {ref}")
    return bad


def main():
    pages = {}
    for lang in LANGS:
        pages[HOME[lang]] = home(lang)
        pages[EXP[lang]] = experience(lang)
        for i, p in enumerate(PROJECTS):
            pages[f"{DIR[lang]}/{p['slug']}.html"] = project(i, lang)
    for path, html in pages.items():
        out = ROOT / path
        out.parent.mkdir(exist_ok=True)
        out.write_text(html, encoding="utf-8", newline="\n")
    bad = check(pages)
    print(f"{len(pages)} pages écrites, {len(bad)} lien(s) interne(s) cassé(s)")
    for line in bad:
        print(" ", line)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
