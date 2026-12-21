#!/usr/bin/env python3
"""Build the new sveosoft.com into docs/ (GitHub Pages serves that folder).

python3 tools/build.py

Page texts live in tools/content_he.py and tools/content_en.py; this file has
the shared head, header, footer, icons, redirects, sitemap and robots.
Every page keeps the address it had on the old Wix site (<slug>.html is served
at /<slug>), so Google keeps the ranking of each address.
"""
import json
import os
import re
import shutil
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
OUT = os.path.join(ROOT, "docs")
SRC = os.path.join(ROOT, "src")
SITE = "https://www.sveosoft.com"
SC = "https://www.smart-campus.co.il"
VERSION = "20261221b"

CONTACT = {
    "email": "info@sveosoft.com",
    "phone": "050-3503250",
    "phone_intl": "+972-50-350-3250",
    "tel": "+972503503250",
    "street_he": "שדרות ש״י עגנון 24", "city_he": "ירושלים",
    "street_en": "24 Sderot Shai Agnon", "city_en": "Jerusalem",
}


def path(slug):
    """Site-root address of a page, encoded like the old Wix site (lower-case hex)."""
    if slug in ("", "index"):
        return "/"
    q = urllib.parse.quote(slug)
    out, i = [], 0
    while i < len(q):
        if q[i] == "%":
            out.append(q[i:i + 3].lower())
            i += 3
        else:
            out.append(q[i])
            i += 1
    return "/" + "".join(out)


def url(slug):
    return SITE + path(slug)


# ---------------------------------------------------------------- icons
_I = {
    "check": '<path d="M4 12.5l5 5L20 6.5"/>',
    "door": '<path d="M6 21V4.5A1.5 1.5 0 0 1 7.5 3h9A1.5 1.5 0 0 1 18 4.5V21"/><path d="M3 21h18"/><path d="M14.5 12.5h.01"/>',
    "file": '<path d="M14 3H7.5A1.5 1.5 0 0 0 6 4.5v15A1.5 1.5 0 0 0 7.5 21h9a1.5 1.5 0 0 0 1.5-1.5V7z"/><path d="M14 3v4h4"/><path d="M9 12h6M9 16h4"/>',
    "shield": '<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.3-7.5 9.5-4.3-1.2-7.5-4.9-7.5-9.5V6z"/><path d="M9 12l2 2 4-4"/>',
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.4 3.3-5.5 6.5-5.5s5.9 2.1 6.5 5.5"/><path d="M16 4.8a3.5 3.5 0 0 1 0 6.4M18.5 14.8c1.6.8 2.7 2.5 3 5.2"/>',
    "wrench": '<path d="M14.5 6.5a4 4 0 0 0 5 5L21 13l-8 8-3-3 8-8"/><path d="M14.5 6.5L13 5a4 4 0 0 0-5.6 5.2L3 14.6V18h3.4l4.4-4.4"/>',
    "form": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
    "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    "building": '<path d="M4 21V5l8-3v19"/><path d="M12 8l8 3v10"/><path d="M2 21h20M7.5 8h1M7.5 12h1M7.5 16h1M15.5 13h1M15.5 17h1"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10.5" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5l8.5 6 8.5-6"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "people": '<circle cx="12" cy="7.5" r="3.5"/><path d="M5 20.5c.8-3.8 3.6-6 7-6s6.2 2.2 7 6"/>',
    "qr": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
    "map": '<path d="M9 4L3 6.5v13.5L9 17.5l6 2.5 6-2.5V4l-6 2.5z"/><path d="M9 4v13.5M15 6.5V20"/>',
    "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/><path d="M19 19c0 1.5-1.5 2.5-4 2.5h-2"/>',
    "cog": '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
    "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3.5 3.5 0 0 0 0-7H9a3.5 3.5 0 0 1 0-7h6.5"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    "pencil": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
    "rocket": '<path d="M5 15c-1.5 1.5-2 4-2 6 2 0 4.5-.5 6-2"/><path d="M9 15l-3-3c2-5 6-9 14-9 0 8-4 12-9 14z"/><circle cx="15" cy="9" r="1.8"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.5-4.5L3 9"/><path d="M3 4v5h5"/><path d="M4 13a8 8 0 0 0 14.5 4.5L21 15"/><path d="M21 20v-5h-5"/>',
    "award": '<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10A4.5 4.5 0 0 1 12 7.5 4.5 4.5 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>',
}


def icon(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % _I[name])


def logo(href="/", full=False):
    """The original Sveosoft logo (silver, made for a dark background)."""
    if full:
        return ('<a class="logo full" href="%s"><img src="/logo-full.png" width="220" height="74" '
                'alt="Sveosoft, automation of business processes" loading="lazy"></a>' % href)
    return ('<a class="logo" href="%s"><img src="/logo-mark.png" width="150" height="36" alt="Sveosoft"></a>'
            % href)


# ---------------------------------------------------------------- chrome
NAV = {
    "he": [("/#expertise", "תחומי פעילות"), (path("smartcampus"), "Smart Campus"),
           ("/#process", "איך אנחנו עובדים"), (path("about-he"), "אודות"), (path("contacts-he"), "צור קשר")],
    "en": [("/en#expertise", "Expertise"), ("/en#process", "How we work"), ("/en#products", "Smart Campus"),
           ("/en#about", "About"), ("/en#contact", "Contact")],
}


def header(lang, current):
    items = NAV[lang]
    links = "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == current else "", t)
                    for h, t in items)
    if lang == "he":
        other = '<a class="lang" href="/en" lang="en" hreflang="en">EN</a>'
        cta = '<a class="hd-tel" href="tel:%s"><span class="num">%s</span></a>' % (CONTACT["tel"], CONTACT["phone"])
        menu, home = "תפריט", "/"
        mlinks = "".join('<a href="%s">%s</a>' % (h, t) for h, t in items) + \
            '<a href="tel:%s">טלפון: <span class="num">%s</span></a><a href="/en" lang="en">English</a>' % (
                CONTACT["tel"], CONTACT["phone"])
    else:
        other = '<a class="lang" href="/" lang="he" hreflang="he">עברית</a>'
        cta = '<a class="hd-tel" href="tel:%s">%s</a>' % (CONTACT["tel"], CONTACT["phone_intl"])
        menu, home = "Menu", "/en"
        mlinks = "".join('<a href="%s">%s</a>' % (h, t) for h, t in items) + \
            '<a href="tel:%s">Phone: %s</a><a href="/" lang="he">עברית</a>' % (CONTACT["tel"], CONTACT["phone_intl"])
    skip = "דילוג לתוכן" if lang == "he" else "Skip to content"
    return ('<a class="skip" href="#main">%s</a>'
            '<header class="hd"><div class="wrap">%s<nav class="nav" aria-label="%s">%s%s</nav>%s'
            '<details class="mnav"><summary>%s</summary><div class="panel">%s</div></details>'
            '</div></header>' % (skip, logo(home), "ראשי" if lang == "he" else "Main", links, other, cta,
                                 menu, mlinks))


TOPICS = [
    ("מערכת-ניהול-כפרי-נוער-ופנימיות", "מערכת ניהול כפרי נוער ופנימיות"),
    ("פנימיה", "מערכת ניהול פנימיה"),
    ("דיווח-נוכחות", "דיווח נוכחות חניכים ותלמידים"),
    ("מערכת-ניהול-חניכים", "מערכת ניהול חניכים"),
    ("מרכזלמידה", "ניהול מרכז למידה"),
    ("ניהול-מוסדות-חינוך", "ניהול מוסדות חינוך"),
    ("צוותים-של-כפרי-נוער-ופנימיות", "צוותים של כפרי נוער ופנימיות"),
]


BADGES = ('<span class="badges"><img src="/iso-27001.png" width="44" height="44" alt="ISO 27001" loading="lazy">'
          '<img src="/iso-27799.png" width="44" height="44" alt="ISO 27799" loading="lazy"></span>')


def footer(lang):
    c = CONTACT
    if lang == "he":
        topics = "".join('<li><a href="%s">%s</a></li>' % (path(s), t) for s, t in TOPICS)
        return (
            '<footer class="ft"><div class="wrap"><div class="cols">'
            '<div>%s<p class="about">סוואוסופט (Sveosoft) היא חברת תוכנה ישראלית מירושלים, מאז 2016. '
            'אנחנו מאפיינים, מפתחים, מטמיעים ומפעילים מערכות לניהול תהליכים בארגונים, ובהן Smart Campus.</p>%s</div>'
            '<div><h4>החברה</h4><ul><li><a href="/#expertise">תחומי פעילות</a></li><li><a href="/#process">איך אנחנו עובדים</a></li>'
            '<li><a href="%s">אודות</a></li><li><a href="%s">צור קשר</a></li><li><a href="/en" lang="en">English</a></li></ul></div>'
            '<div><h4>Smart Campus</h4><ul><li><a href="%s">Smart Campus</a></li>%s</ul></div>'
            '<div><h4>יצירת קשר</h4><ul><li><a href="tel:%s" class="num">%s</a></li>'
            '<li><a href="mailto:%s">%s</a></li><li>%s, %s</li>'
            '<li><a href="%s/" rel="noopener">לאתר Smart Campus</a></li></ul></div>'
            '</div><div class="bottom"><span>© 2016–2026 סוואוסופט (Sveosoft). כל הזכויות שמורות.</span>'
            '<a href="/accessibility">הצהרת נגישות</a></div></div></footer>'
            % (logo("/", full=True), BADGES, path("about-he"), path("contacts-he"), path("smartcampus"), topics,
               c["tel"], c["phone"], c["email"], c["email"], c["street_he"], c["city_he"], SC))
    return (
        '<footer class="ft"><div class="wrap"><div class="cols">'
        '<div>%s<p class="about">Sveosoft is an Israeli software company based in Jerusalem, founded in 2016. '
        'We design, build, roll out and run systems that manage how organisations work, including Smart Campus.</p>%s</div>'
        '<div><h4>Company</h4><ul><li><a href="/en#expertise">Expertise</a></li><li><a href="/en#process">How we work</a></li>'
        '<li><a href="/en#about">About</a></li><li><a href="/" lang="he">עברית</a></li></ul></div>'
        '<div><h4>Smart Campus</h4><ul><li><a href="%s/en/" rel="noopener">Smart Campus website</a></li>'
        '<li><a href="%s/meet/" rel="noopener">Book a demo</a></li></ul></div>'
        '<div><h4>Contact</h4><ul><li><a href="tel:%s">%s</a></li><li><a href="mailto:%s">%s</a></li>'
        '<li>%s, %s, Israel</li></ul></div>'
        '</div><div class="bottom"><span>© 2016–2026 Sveosoft. All rights reserved.</span>'
        '<a href="/accessibility" lang="he">Accessibility statement (Hebrew)</a></div></div></footer>'
        % (logo("/en", full=True), BADGES, SC, SC, c["tel"], c["phone_intl"], c["email"], c["email"],
           c["street_en"], c["city_en"]))


def head(p):
    lang = p["lang"]
    canon = url(p["slug"]) if p["slug"] != "index" else SITE + "/"
    alt = ""
    if p.get("alt"):
        for hl, slug in p["alt"]:
            href = SITE + "/" if slug == "index" else url(slug)
            alt += '<link rel="alternate" hreflang="%s" href="%s">' % (hl, href)
        alt += '<link rel="alternate" hreflang="x-default" href="%s/">' % SITE
    ld = ""
    for block in p.get("ld", []):
        ld += '<script type="application/ld+json">%s</script>' % json.dumps(block, ensure_ascii=False)
    og_locale = "he_IL" if lang == "he" else "en_US"
    return (
        '<!doctype html><html lang="%s" dir="%s" class="no-js"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>%s</title><meta name="description" content="%s">'
        '%s<link rel="canonical" href="%s">%s'
        '<meta property="og:type" content="website"><meta property="og:site_name" content="Sveosoft">'
        '<meta property="og:locale" content="%s"><meta property="og:title" content="%s">'
        '<meta property="og:description" content="%s"><meta property="og:url" content="%s">'
        '<meta property="og:image" content="%s/og.png"><meta property="og:image:width" content="1200">'
        '<meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
        '<meta name="theme-color" content="#1F2731"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">'
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Assistant:wght@400;500;600;700;800&display=swap">'
        '<link rel="stylesheet" href="/style.css?v=%s">%s</head>'
        % (lang, "rtl" if lang == "he" else "ltr", esc(p["title"]), esc(p["desc"]),
           '<meta name="robots" content="noindex">' if p.get("noindex") else "", canon, alt,
           og_locale, esc(p["title"]), esc(p["desc"]), canon, SITE, VERSION, ld))


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def nowrap(html):
    """Keep "ISO 27001", "Smart Campus" and similar on one line. Text between tags only, never inside attributes."""
    def fix(m):
        t = m.group(1).replace('Smart Campus', 'Smart\u00a0Campus')
        t = re.sub(r'(?<!\w)([בלמוה]-Smart\u00a0Campus)', r'<span class="nw">\1</span>', t)
        t = re.sub(r'(?<![\w/])(ISO \d{4,5}|WCAG 2\.1)', r'<span class="nw">\1</span>', t)
        return '>' + t + '<'
    return re.sub(r'>([^<]+)<', fix, html)


def render(p):
    if p.get("bare"):  # a page of its own, without the site menu and footer (/work)
        return (head(p) + '<body class="bare">' + nowrap(p["body"]) +
                '<script src="/main.js?v=%s" defer></script></body></html>' % VERSION)
    current = path(p["slug"]) if p["slug"] != "index" else "/"
    return (head(p) + "<body>" + header(p["lang"], current) + '<main id="main">' + nowrap(p["body"]) +
            "</main>" + footer(p["lang"]) +
            '<script src="/main.js?v=%s" defer></script></body></html>' % VERSION)


def redirect_page(target):
    """Old address that has no new page: an instant redirect Google treats as permanent."""
    absu = target if target.startswith("http") else (SITE + target)
    return ('<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">'
            '<title>Sveosoft</title><link rel="canonical" href="%s">'
            '<meta http-equiv="refresh" content="0; url=%s">'
            '<script>location.replace(%s)</script></head><body>'
            '<p><a href="%s">המשך</a></p></body></html>' % (absu, target, json.dumps(target), target))


# Google Forms of Hanoar Hatsioni youth village (חוות הנוער הציוני), linked from the old Wix /work page.
# Old addresses (/workhours, /preparation1 ...) redirect straight to them, see REDIRECTS in build.py.
FORMS = {
    "workhours": "https://docs.google.com/forms/d/e/1FAIpQLSfOmDsPO0OpreU9hbDzK2_EE_h3qCZvkS8Ek6hL6oDjMRouSQ/viewform",
    "preparation1": "https://docs.google.com/forms/d/e/1FAIpQLSfWc_FE-eHyvv75SlcTNWtDMc-Ip-gjpdceTEr67qTZE0TOXw/viewform",
    "preparation2": "https://docs.google.com/forms/d/e/1FAIpQLSdI7U_w7I5sMuJAJ8oL-n6vgSDWZTiZlEm2CVJpaCBuo2SkKg/viewform",
    "sec-hours": "https://docs.google.com/forms/d/e/1FAIpQLSdd1e6f-to4wwddrjUXrWZ8vgTX6ZY1lEC4ujTccwmcYAm1hA/viewform",
    "ishur": "https://docs.google.com/forms/d/e/1FAIpQLSeMPIljr1osQdok_Edt2zbGE9OnVsoq4QOJHm8D9tkyV1cXxw/viewform",
    "covid": "https://docs.google.com/forms/d/e/1FAIpQLSec4CVOR7BJGLem6HirudUgE9-YFCCuc25d1e9EVwxBVuM9Zg/viewform",
}


# Old Wix addresses without a page of their own -> where they go now.
REDIRECTS = {
    "shirutim": "/", "automation-of-business-processes-he": "/", "aplikaciot-mutamot": "/",
    "projekts-he": "/", "project": "/en", "kopiya-1": "/en",
    "copy-of": "/", "copy-of-1": "/", "copy-of-2": "/", "havilot": "/", "cars": "/",
    "he": "/", "main": "/", "fullscreen-page": "/", "popup-vmz02": "/", "popup-vmz03": "/",
    "kopiya-ip-telefoniya-vmz04": "/",
    # Russian pages of the old site: the English site is the closest
    "ru": "/en", "about": "/en", "contact": "/en", "uslugi": "/en", "otzyvy": "/en",
    "ip-telefoniya": "/en", "po-dlya-mobilnyh": "/en", "automation-of-business-processes": "/en",
    "תמונות": path("smartcampus"), "smartcampus-old": path("smartcampus"),
    "blank": path("contacts-he"), "oleg": path("contacts-he"),
    # Hanoar Hatsioni youth village: forms still in use (list on /work), straight to the Google Form
    "workhours": FORMS["workhours"], "preparation1": FORMS["preparation1"],
    "preparation2": FORMS["preparation2"], "sec-hours": FORMS["sec-hours"],
    "ishur": FORMS["ishur"], "covid": FORMS["covid"],
    # client pages of the old site: straight to the client's own Smart Campus system
    "hava": "https://hava.smart-campus.co.il/", "hava-1": "https://hava.smart-campus.co.il/",
    "hava-new-user": "https://hava.smart-campus.co.il/",
    "neurim": "https://neurim.smart-campus.co.il/", "sc-neurim": "https://neurim.smart-campus.co.il/",
}


def main():
    import content_en
    import content_he
    pages = content_he.pages() + content_en.pages()
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for f in ("style.css", "main.js"):
        shutil.copy(os.path.join(SRC, f), os.path.join(OUT, f))
    for extra in sorted(os.listdir(SRC)):
        if extra.endswith(".png"):
            shutil.copy(os.path.join(SRC, extra), os.path.join(OUT, extra))
    for folder in ("clients", "people", "certs", "farm"):
        shutil.copytree(os.path.join(SRC, folder), os.path.join(OUT, folder))
    seen = set()
    for p in pages:
        name = "index.html" if p["slug"] == "index" else p["slug"] + ".html"
        assert name not in seen, name
        seen.add(name)
        assert len(p["title"]) <= 65, (p["slug"], len(p["title"]))
        assert len(p["desc"]) <= 165, (p["slug"], len(p["desc"]))
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(render(p))
    for slug, target in REDIRECTS.items():
        assert slug + ".html" not in seen, slug
        with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8") as f:
            f.write(redirect_page(target))
    nf = content_he.not_found()
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(render(nf))
    # sitemap: only real pages
    urls = "".join("<url><loc>%s</loc></url>" % (SITE + "/" if p["slug"] == "index" else url(p["slug"]))
                   for p in pages if not p.get("noindex"))
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>\n' % urls)
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
    with open(os.path.join(OUT, "CNAME"), "w") as f:
        f.write("www.sveosoft.com\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("pages:", len(pages), "redirects:", len(REDIRECTS), "->", OUT)


if __name__ == "__main__":
    main()
