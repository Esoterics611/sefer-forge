#!/usr/bin/env python3
"""The texts as a store: a card per work on the site's The texts pages, and a page per
work to page through and to send, from catalog/catalog.yaml.

    python scripts/build-catalog.py           # pages and pictures
    python scripts/build-catalog.py --check   # the data and the page images only

Writes:
- the cards into site/library.html and site/he/library.html, between the
  `<!-- catalog:start -->` / `<!-- catalog:end -->` markers (the rest of those pages is
  written by hand): a picture of the work, what it is, its size, and its buttons;
- a page per work with pages to show, site/read/<slug>.html and site/he/read/<slug>.html:
  the viewer (site/viewer.js) open on it, its PDF, a button that copies (on a phone,
  shares) the link to the page shown, what is inside, and three more works. The link
  is what Ronnie sends: read/<slug>.html opens the work, #<n> a page of it, #<doc> or
  #<doc>/<n> another of its documents; the address follows the reader as he pages;
- its picture, site/assets/catalog/<slug>.webp (the cover with a page fanned behind
  it, from the page images of scripts/site-samples.py), and the picture a shared link
  shows (WhatsApp, Facebook), <slug>-og.jpg.

A document with `english_of: <key>` is the English of that pamphlet (2026-12-31): on the hub the two
are one card and one page, the English page opening on the English and the Hebrew on the Hebrew.
A hub (`hubs:`, site/<slug>.html and site/he/<slug>.html) is a page for all that belongs
to one work, one card on The texts: its pamphlets, each a card with its own page and link
to send, then its books (Ronnie, 2026-12-30, the Guide).

Each page's header and footer are taken from the library page of its language, so a
change to the site's navigation reaches them at the next build. An old link to a work
on The texts (library.html#<slug>) forwards to its page. Publish with
scripts/deploy-site.sh. Ronnie, 2026-12-14: "make this more attractive ... like a lean
ecommerce store, show a card with an image and the info ... then open the pdf as you
did before ... a link for each discourse so I can send a link that will take a user to
this page with the current discourse selected".
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "catalog" / "catalog.yaml"
SITE = ROOT / "site"
ASSETS = SITE / "assets" / "catalog"
BASE = "https://esoterics611.github.io/"
LANGS = ("he", "en")

T = {
    "he": {
        "dir": "rtl", "locale": "he_IL", "site": "ספר פורג'", "library": "הספרים",
        "look": "לדפדף", "pdf": "לפתוח את ה־PDF", "pdf_short": "PDF",
        "share": "להעתיק את הקישור", "share_touch": "לשתף", "copied": "הקישור הועתק",
        "inside": "מה בפנים", "more": "עוד מן הספרים", "all": "כל הספרים",
        "page": "עמוד", "of": "מתוך", "zoom": "בגודל מלא", "viewer": "מציג העמודים",
        "prev": "העמוד הקודם", "next": "העמוד הבא", "close": "סגירה", "drag": "· גררו כדי לזוז",
        "sep": "‹", "arrow": "←", "send": "להעתיק קישור", "pp": "עמ׳",
    },
    "en": {
        "dir": "ltr", "locale": "en_US", "site": "Sefer Forge", "library": "The texts",
        "look": "Look inside", "pdf": "Open the PDF", "pdf_short": "PDF",
        "share": "Copy the link", "share_touch": "Share", "copied": "Link copied",
        "inside": "What is inside", "more": "More from The texts", "all": "All the texts",
        "page": "Page", "of": "of", "zoom": "View full size", "viewer": "Page viewer",
        "prev": "Previous page", "next": "Next page", "close": "Close", "drag": "· drag to move around",
        "sep": "›", "arrow": "→", "send": "Copy link", "pp": "pages",
    },
}


def esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def plain(s: str) -> str:
    """The text of an HTML fragment, for a meta tag."""
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def short(s: str, n: int = 300) -> str:
    s = plain(s)
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0].rstrip(",;:·")
    return cut + "…"


def lang_root(lang: str) -> str:
    """The language's folder from the site root."""
    return "he/" if lang == "he" else ""


def href(h: str, lang: str, up: str) -> str:
    """A site-root href (~/ = the language's own folder) as seen from a page `up` levels deep."""
    if re.match(r"^(https?:|mailto:|#)", h):
        return h
    if h.startswith("~/"):
        h = lang_root(lang) + h[2:]
    return up + h


def docs_in_order(w: dict, lang: str) -> list[dict]:
    docs = w.get("docs") or []
    order = w.get("en_order") if lang == "en" else None
    if not order:
        return docs
    by = {d["key"]: d for d in docs}
    return [by[k] for k in order]


def card_spec(w: dict, lang: str) -> tuple[list[str], str]:
    """The pages a work's picture is drawn from, and the picture's name."""
    c = w.get("card")
    if isinstance(c, dict):
        return c[lang], w["slug"] + ("" if lang == "he" else "-" + lang)
    return c, w["slug"]


def page_image(w: dict, ref: str) -> Path:
    key, n = ref.split("/")
    d = next(d for d in w["docs"] if d["key"] == key)
    return SITE / d["dir"] / f"{d['prefix']}-{int(n):02d}.webp"


def check(works: list[dict]) -> list[str]:
    errors = []
    slugs = set()
    for w in works:
        s = w.get("slug", "?")
        if s in slugs:
            errors.append(f"{s}: slug twice")
        slugs.add(s)
        for k in ("title", "kicker", "about"):
            for lang in LANGS:
                if not (w.get(k) or {}).get(lang):
                    errors.append(f"{s}: no {k}.{lang}")
        if not w.get("docs") and not w.get("go"):
            errors.append(f"{s}: neither docs nor go")
        keys = [d["key"] for d in w.get("docs") or []]
        if w.get("en_order") and sorted(w["en_order"]) != sorted(keys):
            errors.append(f"{s}: en_order {w['en_order']} is not the documents {keys}")
        for d in w.get("docs") or []:
            for i, p in enumerate(d["pages"], 1):
                for lang in LANGS:
                    if len(p.get(lang) or []) != 2:
                        errors.append(f"{s}/{d['key']} page {i}: {lang} is not [title, description]")
                for t in ("", "-t"):
                    f = SITE / d["dir"] / f"{d['prefix']}-{i:02d}{t}.webp"
                    if not f.exists():
                        errors.append(f"{s}/{d['key']}: missing {f.relative_to(ROOT)}")
            if d.get("pdf") and not (SITE / d["pdf"].split("?")[0]).exists():
                errors.append(f"{s}/{d['key']}: missing {d['pdf']}")
            f = SITE / d["dir"] / f"{d['prefix']}-{len(d['pages']) + 1:02d}.webp"
            if f.exists():
                errors.append(f"{s}/{d['key']}: {f.relative_to(ROOT)} has no caption")
        if w.get("docs"):
            for lang in LANGS:
                refs, _ = card_spec(w, lang)
                for r in refs or []:
                    try:
                        if not page_image(w, r).exists():
                            errors.append(f"{s}: card page {r} has no image")
                    except (StopIteration, ValueError):
                        errors.append(f"{s}: card page {r} names no document page")
    return errors


# ── pictures ──────────────────────────────────────────────────────────────

def _page(path: Path, height: int) -> Image.Image:
    im = Image.open(path).convert("RGB")
    w = round(im.width * height / im.height)
    im = im.resize((w, height), Image.LANCZOS).convert("RGBA")
    ImageDraw.Draw(im).rectangle([0, 0, w - 1, height - 1], outline=(206, 212, 224, 255))
    return im


def _shadowed(canvas: Image.Image, page: Image.Image, center: tuple[float, float], angle: float,
              blur: int, strength: float) -> None:
    pg = page.rotate(angle, resample=Image.BICUBIC, expand=True)
    x = round(center[0] - pg.width / 2)
    y = round(center[1] - pg.height / 2)
    pad = blur * 3
    mask = Image.new("L", (pg.width + 2 * pad, pg.height + 2 * pad), 0)
    mask.paste(pg.getchannel("A"), (pad, pad))
    mask = mask.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: round(v * strength))
    shadow = Image.new("RGBA", mask.size, (20, 30, 50, 0))
    shadow.putalpha(mask)
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(shadow, (x - pad, y - pad + blur // 2 + 2), shadow)
    canvas.alpha_composite(layer)
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(pg, (x, y), pg)
    canvas.alpha_composite(layer)


def draw(front: Path, back: Path, size: tuple[int, int], fill=None, scale: float = 0.84) -> Image.Image:
    """The cover in front, a page of the work fanned behind it, on a clear (or `fill`) ground."""
    W, H = size
    canvas = Image.new("RGBA", size, fill or (0, 0, 0, 0))
    ph = round(H * scale)
    f, b = _page(front, ph), _page(back, ph)
    pw = f.width
    blur = max(6, ph // 40)
    _shadowed(canvas, b, (W / 2 - pw * 0.22, H / 2 - ph * 0.005), 7, blur, 0.30)
    _shadowed(canvas, f, (W / 2 + pw * 0.12, H / 2 + ph * 0.01), 0, blur, 0.42)
    return canvas


def pictures(works: list[dict]) -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for w in works:
        if not w.get("docs"):
            continue
        for lang in LANGS:
            refs, name = card_spec(w, lang)
            if lang == "en" and name == w["slug"]:
                continue
            front, back = (page_image(w, r) for r in refs)
            draw(front, back, (720, 540)).save(ASSETS / f"{name}.webp", "WEBP", quality=80, method=6)
            og = draw(front, back, (1200, 630), fill=(238, 242, 249, 255), scale=0.86).convert("RGB")
            og.save(ASSETS / f"{name}-og.jpg", "JPEG", quality=84, optimize=True, progressive=True)


# ── cards ─────────────────────────────────────────────────────────────────

VIDEOS = SITE / "assets" / "videos"


def videos(w: dict, lang: str) -> str:
    """`videos:` of a work: the plans in booklets/narration/ made from it. Only what anyone can open on YouTube is shown
    (`public: true` in booklets/narration/youtube.yaml, written by `youtube-publish.py sync`)."""
    if not w.get("videos"):
        return ""
    up = yaml.safe_load((ROOT / "booklets/narration/youtube.yaml").read_text(encoding="utf-8"))["uploaded"]
    out = []
    for name in w["videos"]:
        plan = yaml.safe_load((ROOT / f"booklets/narration/{name}.yaml").read_text(encoding="utf-8"))
        r = up.get(name) or {}
        if not r.get("public"):
            continue
        img, made = VIDEOS / f"{name}.webp", ROOT / "output" / "narration" / name / "thumbnail.jpg"
        if made.exists():
            VIDEOS.mkdir(parents=True, exist_ok=True)
            Image.open(made).convert("RGB").resize((960, 540), Image.LANCZOS).save(img, quality=84)
        if not img.exists():
            sys.exit(f"{name}: no picture {img.relative_to(ROOT)}, and no thumbnail in output/ to make it from")
        url, title = f"https://youtu.be/{r['id']}", esc(plan["title"])
        out.append(f"""      <article class="product">
        <a class="product-img" href="{url}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img src="{'../../' if lang == 'he' else '../'}assets/videos/{name}.webp" width="960" height="540" alt="" loading="lazy"></a>
        <div class="product-body">
          <p class="product-kicker">{'יוטיוב · באנגלית · ' if lang == 'he' else 'YouTube · '}<span dir="ltr">{r['length']}</span></p>
          <h3 class="product-title"><a href="{url}" target="_blank" rel="noopener" lang="en" dir="ltr">{title}</a></h3>
          <div class="product-actions"><span class="btn primary small-btn go">{'לצפייה' if lang == 'he' else 'Watch'}</span></div>
        </div>
      </article>""")
    if not out:
        return ""
    return f"""  <section class="block" id="videos">
    <h2>{'הספר בקול' if lang == 'he' else 'Hear it read'}</h2>
    <div class="products compact videos">
{chr(10).join(out)}
    </div>
  </section>

"""


def first_pdf(w: dict, lang: str) -> str | None:
    for d in docs_in_order(w, lang):
        if d.get("pdf"):
            return d["pdf"]
    return None


def card(w: dict, lang: str, up: str, read: str, eager: bool, h: str = "h2", send: bool = False) -> str:
    """One work as a card. `up` leads from the page to the site root, `read` to the
    folder of the work pages."""
    t = T[lang]
    s = w["slug"]
    if w.get("hub_of"):                                  # one card for all of it: its page, the picture of the work it stands for
        link = f"{up}{lang_root(lang)}{s}.html"
        _, name = card_spec(w["hub_of"], lang)
        pic = f'<img src="{up}assets/catalog/{name}.webp" width="720" height="540" alt=""{"" if eager else " loading=\"lazy\""}>'
        go = w["go"][lang]
    elif w.get("docs"):
        link = f"{read}{s}.html"
        _, name = card_spec(w, lang)
        pic = (f'<img src="{up}assets/catalog/{name}.webp" width="720" height="540" alt=""'
               f'{"" if eager else " loading=\"lazy\""}>')
        go = t["look"]
    else:
        label, target = w["go"][lang]
        link = href(target, lang, up)
        big, small = w["type_cover"][lang]
        pic = (f'<span class="type-page"><b lang="he">{esc(big)}</b><i></i>'
               f'<span>{esc(small)}</span></span>')
        go = label
    badge = f'<span class="badge">{esc(w["badge"][lang])}</span>' if w.get("badge") else ""
    sub = None if w.get("line") else (w.get("subtitle") or {}).get(lang)      # a hub's pamphlet: said once, over all of them
    sub_html = ""
    if sub:
        attrs = ' lang="he" dir="rtl"' if lang == "en" else ""
        sub_html = f'\n        <p class="he-title"{attrs}>{esc(sub)}</p>'
    pdf = first_pdf(w, lang) if w.get("docs") else None
    pdf_html = (f'\n          <a class="btn small-btn" href="{up}{pdf}">{t["pdf_short"]}</a>' if pdf else "")
    if send:
        pdf_html += (f'\n          <button class="btn small-btn send" type="button" data-url="{BASE}{lang_root(lang)}read/{s}.html"'
                     f' data-title="{esc(plain(w["title"][lang]))}" data-touch="{t["share_touch"]}" data-done="{t["copied"]}">{t["send"]}</button>')
    kind = "" if w.get("docs") or w.get("hub_of") else " type"
    return f'''    <article class="product" id="{s}">
      <a class="product-img{kind}" href="{link}" tabindex="-1" aria-hidden="true">{pic}{badge}</a>
      <div class="product-body">
        <p class="product-kicker">{esc(w["kicker"][lang])}</p>
        <{h} class="product-title"><a href="{link}">{w["title"][lang]}</a></{h}>{sub_html}
        <p class="product-about">{(w.get("line") or w["about"])[lang]}</p>
        <div class="product-actions">
          <span class="btn primary small-btn go">{esc(go)}</span>{pdf_html}
        </div>
      </div>
    </article>'''


def store(works: list[dict], lang: str) -> str:
    up = "../" if lang == "he" else ""
    readable = [w["slug"] for w in works if w.get("docs")]
    works = [w.get("hub_card", w) for w in works if not w.get("hub") or w.get("hub_card")]
    cards = "\n".join(card(w, lang, up, "read/", i < 3) for i, w in enumerate(works))
    return f'''  <!-- catalog:start · built by scripts/build-catalog.py from catalog/catalog.yaml: edit there -->
  <script>/* An old link to a work here (library.html#padah) opens its own page. */
  (function () {{ var w = {json.dumps(readable)}, h = location.hash.slice(1);
    if (w.indexOf(h) >= 0) location.replace('read/' + h + '.html'); }})();</script>
  <section id="works" class="block shop">
    <div class="products">
{cards}
    </div>
  </section>
  <!-- catalog:end -->'''


def write_store(works: list[dict]) -> None:
    for lang in LANGS:
        p = SITE / lang_root(lang) / "library.html"
        s = p.read_text(encoding="utf-8")
        new = re.sub(r"  <!-- catalog:start.*?<!-- catalog:end -->", lambda m: store(works, lang), s,
                     count=1, flags=re.S)
        if new == s and "catalog:start" not in s:
            sys.exit(f"{p.relative_to(ROOT)}: no catalog markers")
        p.write_text(new, encoding="utf-8")


# ── a page per work ───────────────────────────────────────────────────────

def chrome(lang: str) -> tuple[str, str, str]:
    """The header, the footer and the fonts' links of the library page of `lang`."""
    s = (SITE / lang_root(lang) / "library.html").read_text(encoding="utf-8")
    head = re.search(r"<header>.*?</header>", s, re.S).group(0)
    foot = re.search(r"<footer>.*?</footer>", s, re.S).group(0)
    fonts = "\n".join(re.findall(r'<link rel="(?:preconnect|stylesheet)" href="https://fonts[^>]*>', s))
    return head, foot, fonts


def deeper(fragment: str) -> str:
    """Relative links of a page one folder up, from a page in read/."""
    return re.sub(r'(href|src)="(?!https?:|mailto:|#|/)([^"]*)"', r'\1="../\2"', fragment)


def work_page(w: dict, works: list[dict], lang: str) -> str:
    t = T[lang]
    other = "en" if lang == "he" else "he"
    s = w["slug"]
    here_url = f"{BASE}{lang_root(lang)}read/{s}.html"
    other_url = f"{BASE}{lang_root(other)}read/{s}.html"
    up = "../../" if lang == "he" else "../"
    head, foot, fonts = chrome(lang)
    head, foot = deeper(head), deeper(foot)
    # the language switch leads to this work in the other language
    other_rel = f"../../read/{s}.html" if lang == "he" else f"../he/read/{s}.html"
    head = re.sub(r'(<a class="lang-toggle" href=")[^"]*', r"\g<1>" + other_rel, head)
    foot = re.sub(r'(<a href=")[^"]*("[^>]*lang="' + other + '")', r"\g<1>" + other_rel + r"\2", foot)

    docs = docs_in_order(w, lang)
    first = docs[0]
    title = plain(w["title"][lang])
    sub = (w.get("subtitle") or {}).get(lang) or ""
    sub_attrs = ' lang="he" dir="rtl"' if lang == "en" else ""
    _, pic = card_spec(w, lang)

    tabs = ""
    if len(docs) > 1:
        def tab_lang(d: dict) -> str:
            if lang == "he" and d.get("ltr") and not re.search("[א-ת]", d["tab"][lang]):
                return ' lang="en"'
            if lang == "en" and re.search("[א-ת]", d["tab"][lang]):
                return ' lang="he"'
            return ""
        buttons = "\n".join(
            f'        <button role="tab" aria-selected="{str(i == 0).lower()}" data-doc="{d["key"]}"'
            f'{tab_lang(d)}>{esc(d["tab"][lang])} <span>{esc(d["note"][lang])}</span></button>'
            for i, d in enumerate(docs))
        tabs = f'      <div class="tabs" role="tablist">\n{buttons}\n      </div>\n'

    links = "".join(
        f'\n        <a class="btn" href="{href(l["href"], lang, up)}">{esc(l[lang])}</a>'
        for l in w.get("links") or [])
    pdf = first.get("pdf")
    p1 = first["pages"][0][lang]
    img1 = f'{up}{first["dir"]}{first["prefix"]}-01.webp'

    viewer = {
        "start": first["key"], "rtl": lang == "he", "hash": True,
        "t": {"page": t["page"], "of": t["of"]},
        "docs": {d["key"]: {
            "name": d["name"][lang], "label": d["tab"][lang], "dir": up + d["dir"],
            "prefix": d["prefix"], **({"pdf": up + d["pdf"]} if d.get("pdf") else {}),
            **({"ltr": True} if d.get("ltr") else {}),
            "pages": [p[lang] for p in d["pages"]]} for d in docs},
    }
    data = json.dumps(viewer, ensure_ascii=False, indent=1).replace("</", "<\\/")

    crumb = ""
    if w.get("hub"):                                     # the others of its hub, and the way back to it
        mine = [x for x in works if x.get("hub") is w["hub"] and not x.get("forward")]
        crumb = (f'<a href="../{w["hub"]["slug"]}.html">{esc(plain(w["hub"]["title"][lang]))}</a> '
                 f'<span aria-hidden="true">{t["sep"]}</span> ')
    else:
        mine = [x for x in works if x.get("docs") and not x.get("hub")]
    i = mine.index(w)
    more = [mine[(i + k) % len(mine)] for k in range(1, min(4, len(mine)))]
    more_cards = "\n".join(card(x, lang, up, "", False, "h3") for x in more)

    return f'''<!doctype html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · {esc(t["site"])}</title>
<meta name="description" content="{esc(short(w["about"][lang]))}">
<link rel="canonical" href="{here_url}">
<link rel="alternate" hreflang="{lang}" href="{here_url}">
<link rel="alternate" hreflang="{other}" href="{other_url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(plain(sub) or short(w["about"][lang], 200))}">
<meta property="og:image" content="{BASE}assets/catalog/{pic}-og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{here_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(t["site"])}">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}assets/favicon.webp" type="image/webp">
{fonts}
<link rel="stylesheet" href="{up}style.css">
</head>
<!-- built by scripts/build-catalog.py from catalog/catalog.yaml: edit there -->
<body class="home">
{head}

<main class="reader">
  <p class="crumbs"><a href="../library.html">{esc(t["library"])}</a> <span aria-hidden="true">{t["sep"]}</span> {crumb}{esc(w.get("crumb", {}).get(lang) or title)}</p>
  <div class="reader-head">
    <div>
      <p class="product-kicker">{esc(w["kicker"][lang])}</p>
      <h1>{w["title"][lang]}</h1>
      {f'<p class="he-title"{sub_attrs}>{esc(sub)}</p>' if sub else ""}
    </div>
    <div class="reader-actions">
      <a class="btn primary" id="pdf-link" href="{up + pdf if pdf else "#"}" target="_blank" rel="noopener"{"" if pdf else ' style="display:none"'}>{t["pdf"]}</a>
      <button class="btn" id="share" type="button" data-touch="{t["share_touch"]}" data-done="{t["copied"]}">{t["share"]}</button>{links}
    </div>
  </div>

  <section id="pages">
    <div class="viewer" id="viewer" tabindex="0" aria-label="{t["viewer"]}">
{tabs}      <div class="stage">
        <div class="frame">
          <button class="turn prev" aria-label="{t["prev"]}">‹</button>
          <a class="sheet" href="{img1}" target="_blank" rel="noopener">
            <img id="page-img" src="{img1}" width="1240" height="1754"
                 alt="{esc(t["page"])} 1 {esc(t["of"])} {esc(first["name"][lang])}: {esc(p1[0])}">
          </a>
          <button class="turn next" aria-label="{t["next"]}">›</button>
        </div>
        <aside class="info" aria-live="polite">
          <p class="count" id="page-count">{t["page"]} 1 {t["of"]} {len(first["pages"])}</p>
          <h4 id="page-title">{esc(p1[0])}</h4>
          <p id="page-desc">{esc(p1[1])}</p>
          <div class="info-actions">
            <button class="btn small-btn" id="zoom">{t["zoom"]}</button>
          </div>
        </aside>
      </div>
      <div class="thumbs" id="thumbs"></div>
    </div>
  </section>

{videos(w, lang)}  <section class="block about-work">
    <h2>{t["inside"]}</h2>
    <p class="prose">{w["about"][lang]}</p>
  </section>

  <section class="block">
    <h2>{t["more"]}</h2>
    <div class="products compact">
{more_cards}
    </div>
    <p class="more-pages"><a href="../library.html">{t["all"]} {t["arrow"]}</a></p>
  </section>
</main>

<div class="lightbox" id="lightbox" hidden>
  <div class="lb-bar">
    <span><span id="lb-count"></span> <span class="lb-hint">{t["drag"]}</span></span>
    <span class="lb-buttons">
      <button id="lb-prev" aria-label="{t["prev"]}">‹</button>
      <button id="lb-next" aria-label="{t["next"]}">›</button>
      <button id="lb-close" aria-label="{t["close"]}">✕</button>
    </span>
  </div>
  <div class="lb-scroll"><img id="lb-img" alt=""></div>
</div>

{foot}

<script>
window.SF_VIEWER = {data};
</script>
<script src="{up}viewer.js"></script>
<script>
/* The link to the page shown: copied on a computer, shared from a phone. */
(function () {{
  var b = document.getElementById('share'), label = b.textContent;
  var touch = window.matchMedia && matchMedia('(pointer: coarse)').matches && navigator.share;
  if (touch) b.textContent = label = b.dataset.touch;
  b.addEventListener('click', function () {{
    var url = location.href;
    if (touch) {{ navigator.share({{ title: document.title, url: url }}).catch(function () {{}}); return; }}
    var done = function () {{ b.textContent = b.dataset.done + ' ✓'; setTimeout(function () {{ b.textContent = label; }}, 2200); }};
    if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, function () {{ window.prompt('', url); }});
    else window.prompt('', url);
  }});
}})();
</script>
</body>
</html>
'''


HE_NUM = ["א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט", "י", "י״א", "י״ב", "י״ג", "י״ד"]

SEND_JS = """<script>
/* The link of one card: copied on a computer, shared from a phone. */
(function () {
  var touch = window.matchMedia && matchMedia('(pointer: coarse)').matches && navigator.share;
  document.querySelectorAll('.send').forEach(function (b) {
    if (touch) b.textContent = b.dataset.touch;
    var label = b.textContent;
    b.addEventListener('click', function () {
      var url = b.dataset.url;
      if (touch) { navigator.share({ title: b.dataset.title, url: url }).catch(function () {}); return; }
      var done = function () { b.textContent = b.dataset.done + ' ✓'; setTimeout(function () { b.textContent = label; }, 2200); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, function () { window.prompt('', url); });
      else window.prompt('', url);
    });
  });
})();
</script>"""


def expand(works: list[dict], hubs: list[dict]) -> list[dict]:
    """The hubs' pamphlets as works of their own, each with its page; what belongs to a hub knows it."""
    by = {w["slug"]: w for w in works}
    out = list(works)
    for hub in hubs:
        src = by[hub["pamphlets"]["work"]]
        src["forward"] = {d["key"]: f"{hub['slug']}-{d.get('english_of') or d['key']}" for d in src["docs"]}
        src["hub"] = hub
        hub["cards"] = []
        twins = {d["english_of"]: d for d in src["docs"] if d.get("english_of")}
        for d in src["docs"]:
            if d.get("english_of"):
                continue
            one = {"slug": f"{hub['slug']}-{d['key']}", "hub": hub, "docs": [d], "card": [f"{d['key']}/1", f"{d['key']}/{d['back']}"],
                   "title": d["tab"], "line": d["about"], "kicker": d["kicker"], "subtitle": hub["subtitle"], "videos": d.get("videos"),
                   "about": {lang: f"{d['about'][lang]} {hub['pamphlets']['about'][lang]}" for lang in LANGS}}
            if d["key"] in twins:                        # the same pamphlet in English: one card, one address, two documents; each language opens on its own
                e = twins[d["key"]]
                one["docs"] = [{**d, "tab": {"he": "עברית", "en": "Hebrew"}}, {**e, "ltr": True, "tab": {"he": "אנגלית", "en": "English"}}]
                one["en_order"] = [e["key"], d["key"]]
                one["card"] = {"he": one["card"], "en": [f"{e['key']}/1", f"{e['key']}/{e['back']}"]}
                one["kicker"] = e["kicker"]
            hub["cards"].append(one)
            out.append(one)
        for s in hub["works"]["list"]:
            by[s]["hub"] = hub
        at = by[hub["at"]]
        at["hub_card"] = {"slug": hub["slug"], "hub_of": at, **{k: hub[k] for k in ("title", "subtitle", "kicker", "about", "go")}}
    return out


def forward_page(w: dict, lang: str) -> str:
    """An address once given out: a work whose documents are now pages of their own."""
    hub = w["hub"]
    return f'''<!doctype html>
<html lang="{lang}" dir="{T[lang]["dir"]}">
<head>
<meta charset="utf-8">
<title>{esc(plain(hub["title"][lang]))}</title>
<meta property="og:title" content="{esc(plain(hub["title"][lang]))}">
<meta property="og:image" content="{BASE}assets/catalog/{w["slug"]}-og.jpg">
<script>
var m = {json.dumps(w["forward"])}, k = location.hash.slice(1).split('/');
location.replace(m[k[0]] ? m[k[0]] + '.html' + (k[1] ? '#' + k[1] : '') : '../{hub["slug"]}.html');
</script>
<noscript><meta http-equiv="refresh" content="0; url=../{hub["slug"]}.html"></noscript>
</head>
<body><a href="../{hub["slug"]}.html">{esc(plain(hub["title"][lang]))}</a></body>
</html>
'''


def hub_page(hub: dict, by: dict[str, dict], lang: str) -> str:
    t = T[lang]
    other = "en" if lang == "he" else "he"
    s, up = hub["slug"], "../" if lang == "he" else ""
    here_url, other_url = (f"{BASE}{lang_root(x)}{s}.html" for x in (lang, other))
    head, foot, fonts = chrome(lang)
    other_rel = f"../{s}.html" if lang == "he" else f"he/{s}.html"
    head = re.sub(r'(<a class="lang-toggle" href=")[^"]*', r"\g<1>" + other_rel, head)
    foot = re.sub(r'(<a href=")[^"]*("[^>]*lang="' + other + '")', r"\g<1>" + other_rel + r"\2", foot)
    title = plain(hub["title"][lang])
    sub_attrs = ' lang="he" dir="rtl"' if lang == "en" else ""
    _, pic = card_spec(by[hub["pamphlets"]["work"]], lang)
    pamphlets = "\n".join(card(w, lang, up, "read/", i < 3, "h3", send=True) for i, w in enumerate(hub["cards"]))
    books = "\n".join(card(by[x], lang, up, "read/", True, "h3", send=True) for x in hub["works"]["list"])
    one = hub.get("singles")
    singles = ""
    if one:
        def item(n: int, x: dict) -> str:
            num = HE_NUM[n - 1] + ("׳" if n < 11 else "") if lang == "he" else f"{n}"
            return (f'        <li><a href="{up}{x["pdf"]}"><span class="n">{num}</span> <span class="tt">{esc(x[lang])}</span> '
                    f'<span class="pp">{x["pages"]} {t["pp"]}</span></a></li>')
        parts = "\n".join(f'      <div>\n        <h3>{esc(p[lang])}</h3>\n        <ol class="singles">\n'
                          + "\n".join(item(n, x) for n, x in enumerate(p["list"], 1)) + "\n        </ol>\n      </div>" for p in one["parts"])
        singles = f'''
  <section class="block shop" id="secrets">
    <h2>{one["title"][lang]}</h2>
    <p class="prose">{one["lead"][lang]}</p>
    <div class="single-parts">
{parts}
    </div>
  </section>
'''
    return f'''<!doctype html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · {esc(t["site"])}</title>
<meta name="description" content="{esc(short(hub["about"][lang]))}">
<link rel="canonical" href="{here_url}">
<link rel="alternate" hreflang="{lang}" href="{here_url}">
<link rel="alternate" hreflang="{other}" href="{other_url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(short(hub["about"][lang], 200))}">
<meta property="og:image" content="{BASE}assets/catalog/{pic}-og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{here_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(t["site"])}">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}assets/favicon.webp" type="image/webp">
{fonts}
<link rel="stylesheet" href="{up}style.css">
</head>
<!-- built by scripts/build-catalog.py from catalog/catalog.yaml (hubs:): edit there -->
<body class="home">
{head}

<main>
  <p class="crumbs"><a href="library.html">{esc(t["library"])}</a> <span aria-hidden="true">{t["sep"]}</span> {esc(title)}</p>
  <h1>{hub["title"][lang]}</h1>
  <p class="he-title fit"{sub_attrs}>{esc(hub["subtitle"][lang])}</p>
  <p class="lead">{hub["about"][lang]}</p>

  <section class="block shop" id="pamphlets">
    <h2>{hub["pamphlets"]["title"][lang]}</h2>
    <p class="prose">{hub["pamphlets"]["lead"][lang]}</p>
    <div class="products">
{pamphlets}
    </div>
  </section>
{singles}
  <section class="block shop" id="book">
    <h2>{hub["works"]["title"][lang]}</h2>
    <div class="products">
{books}
    </div>
  </section>
</main>

{foot}

{SEND_JS}
</body>
</html>
'''


def write_hubs(works: list[dict], hubs: list[dict]) -> None:
    by = {w["slug"]: w for w in works}
    for hub in hubs:
        for lang in LANGS:
            (SITE / lang_root(lang) / f"{hub['slug']}.html").write_text(hub_page(hub, by, lang), encoding="utf-8")


def write_pages(works: list[dict]) -> list[Path]:
    written = []
    for lang in LANGS:
        folder = SITE / lang_root(lang) / "read"
        folder.mkdir(parents=True, exist_ok=True)
        keep = set()
        for w in works:
            if not w.get("docs"):
                continue
            p = folder / f"{w['slug']}.html"
            p.write_text(forward_page(w, lang) if w.get("forward") else work_page(w, works, lang), encoding="utf-8")
            keep.add(p.name)
            written.append(p)
        for old in folder.glob("*.html"):
            if old.name not in keep:
                old.unlink()
    return written


def main(argv: list[str]) -> int:
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    hubs = data.get("hubs") or []
    works = expand(data["works"], hubs)
    errors = check(works)
    errors += [f"{h['slug']}: missing {x['pdf']}" for h in hubs for p in (h.get("singles") or {}).get("parts", [])
               for x in p["list"] if not (SITE / x["pdf"]).exists()]
    for e in errors:
        print("catalog:", e, file=sys.stderr)
    if errors:
        return 1
    if "--check" in argv:
        print(f"catalog: {len(works)} works, every page and picture in place")
        return 0
    pictures(works)
    write_store(works)
    pages = write_pages(works)
    write_hubs(works, hubs)
    cards = sum(1 for w in works if not w.get("hub") or w.get("hub_card"))
    print(f"catalog: {cards} cards on each of the library pages, {len(pages)} work pages, {len(hubs)} page(s) of a work and its pamphlets, "
          f"pictures in {ASSETS.relative_to(ROOT)}")
    print("Publish with: bash scripts/deploy-site.sh")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
