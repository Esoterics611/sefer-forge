#!/usr/bin/env python3
"""The dedications store: site/he/dedicate.html and site/dedicate.html from
dedications/dedications.yaml.

    python scripts/build-dedications.py

Every part of the work a supporter can dedicate, discourse by discourse, with
its price (or "by arrangement") and its buttons: PayBox (from Israel) and PayPal
(from anywhere) once `pay:` in the data holds their links (docs/payments.md),
then an email with the dedication's wording; an item by arrangement, or any
item while no link is set, an email to the project's address. With a link set,
a "give any amount" band opens the page. A dedication already taken shows
instead of the buttons. The same buttons go into a band near the top of the
Give pages (site/give.html, site/he/give.html, between the give-band
markers), so a reader who comes from a booklet sees them first. Publish with
scripts/deploy-site.sh. The money never
passes through Chayolei, which takes none.

`show_prices: false` in the data keeps every amount off the site (the
suggested amounts, each item's price, the amount a PayPal.me link carries):
the prices stay in the data, the pages ask for any amount (Ronnie, 2026-12-09).
"""
from __future__ import annotations

import html
import sys
from pathlib import Path
from urllib.parse import quote, urlparse

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "dedications" / "dedications.yaml"

T = {
    "he": {
        "dir": "rtl", "locale": "he_IL",
        "title": "לתמוך בעבודה · ספר פורג'",
        "desc": "כל חלק מעבודת ספר פורג' אפשר להקדיש לכבוד אדם יקר, לזכותו או לעילוי נשמת: חוברת, פרק, תרגום, סדרת שיעורים, כרך או שנה.",
        "h1": "לתמוך בעבודה",
        "lead": "אפשר לתרום בכל סכום, או להקדיש חלק מן העבודה לכבוד אדם יקר, לזכותו או לעילוי נשמת. ההקדשה מודפסת בחלק שהקדשתם, ומופיעה כאן.",
        "ded_h": "להקדיש חלק",
        "steps": ["בוחרים חלק.", "כותבים את נוסח ההקדשה: לכבוד, לזכות או לעילוי נשמת.", "ההקדשה מודפסת עם החלק, ומופיעה בדף הזה."],
        "steps_pay": ["בוחרים חלק.", "משלמים ב‑PayBox (מישראל) או ב‑PayPal (מכל מקום).", "שולחים לנו את נוסח ההקדשה: לכבוד, לזכות או לעילוי נשמת.", "ההקדשה מודפסת עם החלק, ומופיעה בדף הזה."],
        "paybox": "תשלום ב‑PayBox",
        "paypal": "תשלום ב‑PayPal",
        "wording": "שלחו לנו את נוסח ההקדשה",
        "any_h": "להדפיס חוברות לחלוקה",
        "any_p": "החוברות נמסרות ללומדים, לשיעורים ולבתי הכנסת. ואפשר לתת כל סכום לעבודה כולה: לכתיבה, לדפוס ולתרגום.",
        "band_h": "לתמוך בעבודה",
        "band_p": "עוד חוברות בדפוס, ביאור התפילה עד סופו, והתרגומים. אפשר להקדיש חלק לכבוד אדם יקר, לזכותו או לעילוי נשמת.",
        "band_ded": "להקדיש חלק",
        "sugg_label": "סכומים מוצעים",
        "kinds": {"edition": "מהדורה", "part": "חלק", "translation": "תרגום", "series": "שיעורים", "volume": "כרך", "year": "שנה"},
        "arrange": "המחיר בתיאום",
        "write": "כתבו לנו",
        "repeat": "אפשר להקדיש כמה",
        "taken": "הוקדש",
        "subject": "הקדשה: {d} · {i}",
        "pay_on": "PayBox: תשלום מישראל, באפליקציה; כותבים בה את הסכום. PayPal: בכרטיס אשראי או בחשבון PayPal, מכל מקום. אחרי התשלום שלחו לנו את נוסח ההקדשה כפי שיודפס.",
        "pay_mail": "התשלום באתר ייפתח בקרוב. עד אז כתבו לנו: נשלח את הדפים המתאימים, את נוסח ההקדשה כפי שיודפס, ואת דרך התשלום.",
        "other_h": "חלק אחר, או משהו גדול יותר",
        "other_p": "מלמדים, מוסדות, חוקרים והוצאות לאור, ומי שרוצה להקדיש חלק שאינו ברשימה: ספרו לנו מה מדבר אליכם.",
        "nav": [("tzeruf.html", "חכמת השם"), ("library.html", "הספרים"), ("how.html", "איך זה נעשה")],
        "lang": ("../dedicate.html", "en", "English"),
        "give": "לתרום",
        "foot": [("library.html", "הספרים"), ("how.html", "איך זה נעשה"), ("../privacy.html", "מדיניות פרטיות"), ("../terms.html", "תנאי שימוש")],
        "contact": "יצירת קשר",
        "logo_alt": "הסמל של ספר פורג'",
        "name": "ספר פורג'",
        "root": "../",
    },
    "en": {
        "dir": "ltr", "locale": "en_US",
        "title": "Support the work · Sefer Forge",
        "desc": "Any part of Sefer Forge's work can be dedicated in honour of someone dear, for their merit or in memory: a booklet, a chapter, a translation, a lesson series, a volume or a year.",
        "h1": "Support the work",
        "lead": "Give any amount, or dedicate a part of the work in honour of someone dear, for their merit, or in memory. The dedication prints in the part you dedicated, and shows here.",
        "ded_h": "Dedicate a part",
        "steps": ["Choose a part.", "Write the dedication: in honour of, for the merit of, or in memory of.", "The dedication prints with the part, and shows on this page."],
        "steps_pay": ["Choose a part.", "Pay with PayBox (from Israel) or PayPal (from anywhere).", "Send us the dedication: in honour of, for the merit of, or in memory of.", "The dedication prints with the part, and shows on this page."],
        "paybox": "Pay with PayBox",
        "paypal": "Pay with PayPal",
        "wording": "Send us the wording",
        "any_h": "Print booklets to give out",
        "any_p": "The booklets go to learners, classes and synagogues. Or give any amount to the work as a whole: the writing, the print and the translations.",
        "band_h": "Support the work",
        "band_p": "More booklets in print, the morning prayer explained to its end, and the translations. Dedicate a part in honour of someone dear, for their merit or in memory.",
        "band_ded": "Dedicate a part",
        "sugg_label": "Suggested amounts",
        "kinds": {"edition": "Edition", "part": "Part", "translation": "Translation", "series": "Lessons", "volume": "Volume", "year": "Year"},
        "arrange": "Price by arrangement",
        "write": "Write to us",
        "repeat": "Several can dedicate",
        "taken": "Dedicated",
        "subject": "Dedication: {d} · {i}",
        "pay_on": "PayBox is for paying from Israel, in the PayBox app, where you type the amount. PayPal takes a card or a PayPal account, from anywhere. After paying, send us the dedication's wording as it should print.",
        "pay_mail": "Paying on the site opens soon. Until then, write to us: we'll send the pages that fit, the dedication as it will print, and how to pay.",
        "other_h": "Another part, or something larger",
        "other_p": "Teachers, institutions, scholars and publishers, and anyone who wants to dedicate a part not listed here: tell us what speaks to you.",
        "nav": [("tzeruf.html", "The wisdom of the Name"), ("library.html", "The texts"), ("how.html", "How it is made")],
        "lang": ("he/dedicate.html", "he", "עברית"),
        "give": "Give",
        "foot": [("library.html", "The texts"), ("how.html", "How it is made"), ("privacy.html", "Privacy policy"), ("terms.html", "Terms")],
        "contact": "Contact",
        "logo_alt": "The Sefer Forge mark",
        "name": "Sefer Forge",
        "root": "",
    },
}

SYMBOL = {"USD": "$", "ILS": "₪", "EUR": "€", "GBP": "£"}


def e(s: str) -> str:
    return html.escape(s or "", quote=True)


def amount(p, cur: str, lang: str) -> tuple[int, str]:
    """An item's price for one page: (amount, currency). A price per currency
    shows ILS on the Hebrew page and USD on the English one, each falling back
    to the other, then to the first given."""
    if not isinstance(p, dict):
        return int(p), cur
    for c in (("ILS", "USD") if lang == "he" else ("USD", "ILS")) + tuple(p):
        if c in p:
            return int(p[c]), c
    raise ValueError(p)


def price(p, cur: str, lang: str) -> str:
    n, c = amount(p, cur, lang)
    return f"{SYMBOL.get(c, c + ' ')}{n:,}"


def suggestions(data: dict, lang: str) -> list[tuple[str, str, dict]]:
    """The suggested amounts for one page: (shown amount, label, the price mapping)."""
    out = []
    for sg in data.get("suggest") or []:
        amt = {c: n for c, n in sg.items() if c in SYMBOL}
        out.append((price(amt, data.get("currency", "USD"), lang), sg.get(lang) or "", amt))
    return out


def paypal_link(base: str, p, cur: str, lang: str) -> str:
    """A PayPal.me link carries the amount (paypal.me/<name>/180USD); a PayPal
    payment link is used as it is."""
    if p is None or "paypal.me" not in urlparse(base).netloc:
        return base
    n, c = amount(p, cur, lang)
    return f"{base.rstrip('/')}/{n}{c}"


def mailto(addr: str, subject: str) -> str:
    return f"mailto:{addr}?subject={quote(subject)}"


def prices_shown(data: dict) -> bool:
    """Whether the site prints amounts at all (`show_prices`, default true)."""
    return data.get("show_prices", True) is not False


def page(data: dict, lang: str) -> str:
    t = T[lang]
    contact, cur = data["contact"], data.get("currency", "USD")
    pay = data.get("pay") or {}
    paybox, paypal = (pay.get("paybox") or "").strip(), (pay.get("paypal") or "").strip()
    pay_on = bool(paybox or paypal)
    prices = prices_shown(data)
    canon = "https://esoterics611.github.io/" + ("he/" if lang == "he" else "") + "dedicate.html"
    out: list[str] = []
    w = out.append
    w(f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="alternate" hreflang="en" href="https://esoterics611.github.io/dedicate.html">
<link rel="alternate" hreflang="he" href="https://esoterics611.github.io/he/dedicate.html">
<meta property="og:title" content="{e(t['h1'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:image" content="https://esoterics611.github.io/assets/og.jpg">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['locale']}">
<link rel="icon" href="{t['root']}assets/favicon.webp" type="image/webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;700&display=swap">
<link rel="stylesheet" href="{t['root']}style.css">
</head>
<body class="home store">
<!-- Built by scripts/build-dedications.py from dedications/dedications.yaml: edit those, not this. -->
<header>
  <img src="{t['root']}assets/logo.webp" alt="{e(t['logo_alt'])}">
  <a class="name" href="./">{e(t['name'])}</a>
  <nav>
""")
    for href, label in t["nav"]:
        w(f'    <a class="nav-part" href="{href}">{e(label)}</a>\n')
    lh, ll, lt = t["lang"]
    w(f'    <a class="lang-toggle" href="{lh}" lang="{ll}" hreflang="{ll}">{lt}</a>\n')
    w(f'    <a class="nav-give" href="give.html">{e(t["give"])}</a>\n  </nav>\n</header>\n\n<main>\n')
    w(f'  <h1 class="tagline">{e(t["h1"])}</h1>\n  <p class="lead">{e(t["lead"])}</p>\n')
    sugg = suggestions(data, lang) if prices else []
    any_band = pay_on or bool(data.get("suggest"))
    if any_band:
        line = (data.get("suggest_line") or {}).get(lang) if prices else None
        w(f'  <div class="cta-band ded-any" id="any">\n    <h3>{e(t["any_h"])}</h3>\n')
        if line:
            w(f'    <p class="sugg-lead">{e(line)}</p>\n')
        if sugg:
            w(f'    <ul class="sugg" aria-label="{e(t["sugg_label"])}">\n')
            for shown, label, amt in sugg:
                inner = f'<b>{e(shown)}</b><span>{e(label)}</span>'
                if paypal and "paypal.me" in urlparse(paypal).netloc:
                    w(f'      <li><a href="{e(paypal_link(paypal, amt, cur, lang))}">{inner}</a></li>\n')
                else:
                    w(f'      <li>{inner}</li>\n')
            w('    </ul>\n')
        w(f'    <p>{e(t["any_p"])}</p>\n')
        w('    <div class="ded-buy">\n')
        if paybox:
            w(f'      <a class="btn primary" href="{e(paybox)}">{e(t["paybox"])}</a>\n')
        if paypal:
            w(f'      <a class="btn primary" href="{e(paypal)}">{e(t["paypal"])}</a>\n')
        if not pay_on:
            subj = t["subject"].format(d=t["name"], i=t["any_h"])
            w(f'      <a class="btn primary" href="{e(mailto(contact, subj))}">{e(t["write"])}</a>\n')
        w(f'    </div>\n    <p class="small ded-how">{e(t["pay_on"] if pay_on else t["pay_mail"])}</p>\n  </div>\n')
    w(f'  <h2 class="ded-h">{e(t["ded_h"])}</h2>\n')
    steps = t["steps_pay"] if pay_on else t["steps"]
    w('  <ol class="ded-steps">\n' + "".join(f"    <li>{e(s)}</li>\n" for s in steps) + "  </ol>\n")
    if not any_band:
        w(f'  <p class="small ded-how">{e(t["pay_mail"])}</p>\n')
    w('  <nav class="ded-jump" aria-label="' + e(t["ded_h"]) + '">\n')
    for d in data["discourses"]:
        w(f'    <a href="#{e(d["id"])}">{e(d[lang]["title"])}</a>\n')
    w("  </nav>\n")

    for d in data["discourses"]:
        dl = d[lang]
        w(f'\n  <section id="{e(d["id"])}" class="block">\n    <h2>{e(dl["title"])}</h2>\n')
        if dl.get("subtitle"):
            w(f'    <p class="small">{e(dl["subtitle"])}</p>\n')
        w('    <div class="ded-grid">\n')
        for it in d["items"]:
            il = it[lang]
            taken = (it.get("dedicated") or "").strip() and not it.get("repeat")
            w(f'      <article class="card ded" id="{e(it["id"])}">\n')
            w(f'        <p class="ded-kind">{e(t["kinds"].get(it["kind"], it["kind"]))}'
              + (f' · {e(t["repeat"])}' if it.get("repeat") else "") + "</p>\n")
            w(f'        <h3>{e(il["title"])}</h3>\n        <p>{e(il["about"])}</p>\n')
            if taken:
                w(f'        <p class="ded-taken"><b>{e(t["taken"])}:</b> <span dir="auto">{e(it["dedicated"])}</span></p>\n')
            else:
                p = it.get("price")
                if prices:
                    w(f'        <p class="ded-price">{price(p, cur, lang) if p is not None else e(t["arrange"])}</p>\n')
                link = paypal_link(paypal, p if prices else None, cur, lang)
                subj = t["subject"].format(d=dl["title"], i=il["title"])
                if pay_on and p is not None:
                    w('        <div class="ded-buy">\n')
                    if paybox:
                        w(f'          <a class="btn primary" href="{e(paybox)}">{e(t["paybox"])}</a>\n')
                    if paypal:
                        w(f'          <a class="btn primary" href="{e(link)}">{e(t["paypal"])}</a>\n')
                    w("        </div>\n")
                    w(f'        <a class="ded-wording" href="{e(mailto(contact, subj))}">{e(t["wording"])}</a>\n')
                else:
                    w(f'        <a class="btn" href="{e(mailto(contact, subj))}">{e(t["write"])}</a>\n')
            w("      </article>\n")
        w("    </div>\n  </section>\n")

    w(f'  <div class="cta-band">\n    <h3>{e(t["other_h"])}</h3>\n    <p>{e(t["other_p"])}</p>\n'
      f'    <a class="btn primary" href="{e(mailto(contact, t["subject"].format(d=t["name"], i=t["other_h"])))}">{e(t["write"])}</a>\n  </div>\n</main>\n\n<footer>\n')
    for href, label in t["foot"]:
        w(f'  <a href="{href}">{e(label)}</a>\n')
    w(f'  <a href="{e(mailto(contact, t["subject"].format(d=t["name"], i=t["contact"])))}">{e(t["contact"])} ({e(contact)})</a>\n')
    w(f'  <a href="{lh}" lang="{ll}">{lt}</a>\n  <div>© 2026 Ronnie Rendel · Sefer Forge</div>\n</footer>\n</body>\n</html>\n')
    return "".join(out)


def band(data: dict, lang: str) -> str:
    """The support band near the top of a home page: the pay buttons once their
    links are set, and the way to the dedications page."""
    t = T[lang]
    pay = data.get("pay") or {}
    paybox, paypal = (pay.get("paybox") or "").strip(), (pay.get("paypal") or "").strip()
    out = [f'  <section class="give-band" id="support" aria-label="{e(t["band_h"])}">\n',
           f'    <p class="gb-text"><b>{e(t["band_h"])}</b> {e(t["band_p"])}'
           + (f'<span class="gb-sugg">{e(data["suggest_line"][lang])}</span>' if prices_shown(data) and (data.get("suggest_line") or {}).get(lang) else "")
           + '</p>\n',
           '    <div class="gb-btns">\n']
    if paybox:
        out.append(f'      <a class="btn primary" href="{e(paybox)}">{e(t["paybox"])}</a>\n')
    if paypal:
        out.append(f'      <a class="btn primary" href="{e(paypal)}">{e(t["paypal"])}</a>\n')
    if paybox or paypal:
        out.append(f'      <a class="btn" href="dedicate.html">{e(t["band_ded"])}</a>\n')
    else:
        out.append(f'      <a class="btn primary" href="dedicate.html">{e(t["band_ded"])}</a>\n')
        subj = t["subject"].format(d=t["name"], i=t["band_h"])
        out.append(f'      <a class="btn" href="{e(mailto(data["contact"], subj))}">{e(t["write"])}</a>\n')
    out.append("    </div>\n  </section>\n")
    return "".join(out)


START, END = "<!-- give-band:start", "<!-- give-band:end -->"


def put_band(path: Path, html_band: str) -> None:
    s = path.read_text(encoding="utf-8")
    i, j = s.find(START), s.find(END)
    if i < 0 or j < i:
        raise SystemExit(f"{path}: the give-band markers are missing")
    i = s.index("-->", i) + len("-->\n")
    path.write_text(s[:i] + html_band + "  " + s[j:], encoding="utf-8")


def check(data: dict) -> list[str]:
    errs, seen = [], set()
    for lang in ("he", "en"):
        if data.get("suggest") and not (data.get("suggest_line") or {}).get(lang):
            errs.append(f"suggest_line: the {lang} line is missing")
    for sg in data.get("suggest") or []:
        amts = {c: n for c, n in sg.items() if c in SYMBOL}
        if not amts or any(not isinstance(n, int) or n <= 0 for n in amts.values()) or not sg.get("he") or not sg.get("en"):
            errs.append(f"suggest: each needs whole amounts ({'/'.join(SYMBOL)}) and he / en labels: {sg}")
    pay = data.get("pay") or {}
    for key, hosts in (("paybox", ("paybox",)), ("paypal", ("paypal.me", "paypal.com"))):
        url = (pay.get(key) or "").strip()
        if not url:
            continue
        host = urlparse(url).netloc.lower()
        if not url.startswith("https://") or not any(h in host for h in hosts):
            errs.append(f"pay.{key}: not a {key} link: {url}")
    for d in data.get("discourses", []):
        for it in d.get("items", []):
            iid = it.get("id", "?")
            if iid in seen:
                errs.append(f"{iid}: id used twice")
            seen.add(iid)
            for lang in ("he", "en"):
                if not (it.get(lang) or {}).get("title") or not (it.get(lang) or {}).get("about"):
                    errs.append(f"{iid}: {lang} title or about missing")
            if it.get("kind") not in T["en"]["kinds"]:
                errs.append(f"{iid}: unknown kind {it.get('kind')!r}")
            p = it.get("price")
            ok = lambda n: isinstance(n, int) and not isinstance(n, bool) and n > 0
            if isinstance(p, dict):
                if not p or any(c not in SYMBOL or not ok(n) for c, n in p.items()):
                    errs.append(f"{iid}: price per currency must map {'/'.join(SYMBOL)} to whole numbers above 0")
            elif p is not None and not ok(p):
                errs.append(f"{iid}: price must be a whole number above 0, a price per currency, or null")
            if "stripe" in it:
                errs.append(f"{iid}: `stripe` is gone; payment links go in `pay:` at the top")
    return errs


def main() -> int:
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    errs = check(data)
    if errs:
        print("dedications.yaml:\n  " + "\n  ".join(errs), file=sys.stderr)
        return 1
    (ROOT / "site" / "he" / "dedicate.html").write_text(page(data, "he"), encoding="utf-8")
    (ROOT / "site" / "dedicate.html").write_text(page(data, "en"), encoding="utf-8")
    put_band(ROOT / "site" / "he" / "give.html", band(data, "he"))
    put_band(ROOT / "site" / "give.html", band(data, "en"))
    n = sum(len(d["items"]) for d in data["discourses"])
    print(f"dedications: {n} items in {len(data['discourses'])} groups -> site/he/dedicate.html, site/dedicate.html; the band on both Give pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
