"""Hebrew pages of sveosoft.com. Text and the drawn visuals (all names and numbers invented)."""
from build import BADGES, CONTACT, FORMS, SC, SITE, icon, path, url

C = CONTACT
ORG = {"@type": "Organization", "name": "Sveosoft", "url": SITE + "/"}


def crumbs(*items):
    parts = ['<a href="/">סוואוסופט</a>']
    for href, t in items:
        parts.append('<a href="%s">%s</a>' % (href, t) if href else t)
    return '<nav class="crumbs" aria-label="מיקום בדף">%s</nav>' % "<span>/</span>".join(parts)


def bc_ld(items):
    lst = [{"@type": "ListItem", "position": 1, "name": "סוואוסופט", "item": SITE + "/"}]
    for i, (slug, name) in enumerate(items, start=2):
        lst.append({"@type": "ListItem", "position": i, "name": name, "item": url(slug)})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": lst}


TSTRIP = ('<div class="tstrip"><div class="wrap"><ul>'
          '<li>%s<span>מבית <b>סוואוסופט</b>, מאז <span class="num">2016</span></span></li>'
          '<li>%s<span>מעל <b class="num">250</b> מוסדות</span></li>'
          '<li>%s<span><b>ISO 27001</b> ו-<b>ISO 27799</b></span></li>'
          '<li>%s<span>ספק מאושר של <b>משרד החינוך</b></span></li>'
          '</ul></div></div>') % (icon("award"), icon("building"), icon("lock"), icon("check"))


def hero(kick, h1, sub, acts, visual, light=True, crumb="", strip=True):
    return ('<section class="hero%s"><div class="wrap"><div>%s<h1>%s</h1>'
            '<p class="sub">%s</p><div class="acts">%s</div></div><div class="vis">%s</div></div></section>%s'
            % (" light" if light else "", crumb, h1.replace("כפרי נוער", "כפרי\u00a0נוער"), sub, acts, visual,
               TSTRIP if (light and strip) else ""))


def btn(href, text, kind="pri", ext=False):
    rel = ' rel="noopener"' if ext else ""
    return '<a class="btn %s" href="%s"%s>%s</a>' % (kind, href, rel, text)


def cta(title, text, acts):
    return ('<section class="sec"><div class="wrap"><div class="cta rv"><div><h2>%s</h2><p>%s</p></div>'
            '<div class="acts">%s</div></div></div></section>' % (title, text, acts))


def faq(items, title="שאלות נפוצות"):
    qs = "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in items)
    return ('<section class="sec white"><div class="wrap"><div class="sec-head"><h2 class="h2">%s</h2></div>'
            '<div class="faq">%s</div></div></section>' % (title, qs))


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def head_sec(kick, h2, lead="", center=False):
    return ('<div class="sec-head%s"><h2 class="h2">%s</h2>%s</div>'
            % (" center" if center else "", h2, '<p class="lead">%s</p>' % lead if lead else ""))


def card(ic, h, p, href=None, more="לפרטים"):
    if href:
        ext = href.startswith("http")
        return ('<a class="card link rv" href="%s"%s><div class="ic">%s</div><h3>%s</h3><p>%s</p>'
                '<span class="more">%s</span></a>'
                % (href, ' rel="noopener"' if ext else "", icon(ic), h, p, more))
    return '<div class="card rv"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (icon(ic), h, p)


def ticks(items):
    return '<ul class="ticks">%s</ul>' % "".join("<li>%s</li>" % i for i in items)


def sc_link(slug):
    return "%s/modules/%s/" % (SC, slug)


DEMO = SC + "/meet/"
SC_BTNS = (btn(SC + "/", "לאתר Smart Campus", "sc", ext=True) +
           btn(DEMO, "תיאום הדגמה", "alt", ext=True))

FACTS = ('<div class="facts rv"><div class="fact"><b class="num">2016</b><span>שנת ההקמה של סוואוסופט, בירושלים</span></div>'
         '<div class="fact"><b class="num">250+</b><span>מוסדות עובדים עם Smart Campus</span></div>'
         '<div class="fact"><b>ISO 27001</b><span>תקן בינלאומי לאבטחת מידע, לצד תקן הפרטיות ISO 27799</span></div>'
         '<div class="fact"><b>ספק מאושר</b><span>של משרד החינוך</span></div></div>')

AVC = ["#2F8CFF", "#0B7A70", "#9B7BF7", "#E2793B", "#D9468A", "#3A8F5A"]


def person(i, name, sub="", pill="", cls=""):
    initials = "".join(w[0] for w in name.split()[:2])
    return ('<div class="rowi %s"><span class="av" style="background:%s">%s</span>'
            '<span class="nm">%s%s</span>%s</div>'
            % (cls, AVC[i % len(AVC)], initials, name, "<small>%s</small>" % sub if sub else "", pill))


def topic_list():
    from build import TOPICS
    blurbs = {
        "מערכת-ניהול-כפרי-נוער-ופנימיות": ("layers", "יום שלם בכפר נוער, במערכת אחת"),
        "פנימיה": ("home", "חמש שאלות שכל מנהל פנימייה צריך לדעת לענות עליהן"),
        "דיווח-נוכחות": ("check", "המדריך מסמן מהנייד, ההנהלה רואה את כל המוסד"),
        "מערכת-ניהול-חניכים": ("file", "תיק חניך דיגיטלי, לוח חכם וקבוצות"),
        "מרכזלמידה": ("book", "לוח שיעורים, שיבוץ, נוכחות ודוח שעות למורים"),
        "ניהול-מוסדות-חינוך": ("building", "לרשתות, לרשויות ולארגונים עם כמה מוסדות"),
        "צוותים-של-כפרי-נוער-ופנימיות": ("users", "מה רואה ועושה כל תפקיד בכפר"),
    }
    out = ""
    for slug, title in TOPICS:
        ic, b = blurbs[slug]
        out += ('<a class="topic rv" href="%s"><span class="tn">%s</span><span><b>%s</b><small>%s</small></span>'
                '</a>' % (path(slug), icon(ic), title, b))
    out += ('<a class="topic rv" href="%s/modules/" rel="noopener"><span class="tn">%s</span><span><b>כל המודולים של Smart Campus</b>'
            '<small>עמוד לכל מודול באתר המוצר</small></span></a>' % (SC, icon("layers")))
    return '<div class="topics">%s</div>' % out


# ================================================================== company blocks (shared by several pages)
EXPERTISE = [
    ("ניהול מוסדות חינוך ופנימיות",
     "נוכחות, תיק חניך, אישורי יציאה, מרכזי למידה, חוגים וקשר עם ההורים. Smart Campus משמש היום מעל 250 מוסדות.",
     ("smartcampus", "על Smart Campus")),
    ("אבטחה ובקרת כניסה",
     "עמדת שער, קוד QR אישי שמתחלף כל 15 שניות, חיבור לשערים ולבקרים ולוח בקרה לקב״ט.",
     ("sc:security", "בקרת הכניסה של Smart Campus")),
    ("אחזקה וקריאות שירות",
     "קריאה נפתחת מהנייד עם תמונה, מגיעה לאיש המקצוע הנכון ונסגרת רק כשהמדווח מאשר שהתקלה תוקנה.",
     ("sc:maintenance", "האחזקה ב-Smart Campus")),
    ("צוותים, משמרות ושעות עבודה",
     "דיווחי שעות, אישורים ודוחות מוכנים לשכר, לפי תפקיד, לפי אתר ולפי תוכנית.", None),
    ("מוקדי שירות וניהול לקוחות",
     "מערכות למוקדי שירות ו-CRM: טלפוניה בענן, כרטיס לקוח שעולה בשיחה נכנסת, הודעות ומעקב.", None),
    ("אוטומציה של תהליכים עסקיים",
     "טפסים, אישורים, תזכורות ודוחות שקורים לבד, במקום אקסלים, ניירת וקבוצות וואטסאפ.", None),
    ("אפליקציות לצוותים בשטח",
     "משימות, מיקום, דיווחים ותמונות מהשטח, בנייד, לעובדים שלא יושבים מול מחשב.", None),
    ("לוחות בקרה לרשתות ולרשויות",
     "תמונה אחת של מוסדות ותוכניות רבים, עם הרשאות לכל רמה ודוחות מוכנים.",
     ("ניהול-מוסדות-חינוך", "ניהול מוסדות חינוך")),
]

PROCESS = [
    ("מכירים את השטח", "יושבים עם מי שעושה את העבודה, ומבינים איפה היום הולך לאיבוד."),
    ("מאפיינים פתרון", "מגדירים מה המערכת עושה, בשביל מי ובאיזה סדר, בלי סעיפים מיותרים."),
    ("מפתחים ובודקים", "בונים על תשתית שכבר עובדת במאות מוסדות, ובודקים מול מקרים אמיתיים."),
    ("מטמיעים ומדריכים", "הדרכה לכל תפקיד, בעברית, עד שהצוות עובד עם המערכת לבד."),
    ("מלווים ומשפרים", "תמיכה שוטפת ושיפורים קבועים, שמגיעים לכל הלקוחות."),
]

QUOTES = [
    ("המערכת לא מתחילה ונגמרת במדריך שלהם. המערכת רואה אותו.", "אלי נאבוטובסקי",
     "מנהל הפנימייה", "כפר הנוער כפר סילבר", "eli"),
    ("אני ממש מרגישה יותר בנחת. סוף סוף להתעסק בילד עצמו.", "עדן ארביב",
     "מדריכת כיתה יא׳, נעל״ה", "כפר הנוער עיינות", "eden"),
    ("זה עשה לנו המון סדר, וגרם לנו להיות אנשי חינוך טובים יותר.", "מאי פינטו",
     "רכזת חינוך", "כפר הנוער כפר סילבר", "may"),
]

# the 28 client logos the owner already shows on smart-campus.co.il (same order)
LOGOS = [("c10.png", "הדסה נעורים"), ("c12.png", "בן שמן"), ("c14.png", "ימין אורד"), ("c26.png", "כדורי"),
         ("c25.png", "כנות"), ("c19.png", "עיינות"), ("c13.jpg", "כפר סילבר"), ("c30.jpg", "מבואות ים"),
         ("c22.png", "ויצו הדסים"), ("c08.png", "מקוה ישראל"), ("c28.png", "רמת הדסה"), ("c09.png", "יאסא"),
         ("c29.png", "מל״י"), ("c15.png", "ניצנה"), ("c02.png", "חוות הנוער הציוני"), ("c32.jpg", "קרית יערים"),
         ("c11.jpg", "עתיד רזיאל"), ("c18.jpg", "יוענה ז׳בוטינסקי"), ("c24.png", "ויצו נחלת יהודה"),
         ("c27.png", "מנוף"), ("c17.png", "מבואות עירון"), ("c16.png", "שומריה"), ("c00.png", "עין כרמית"),
         ("c01.webp", "אמית"), ("c07.png", "ישיבת בני עקיבא מטה בנימין"), ("c04.png", "מכון ברנקו וייס"),
         ("c03.png", "גיא"), ("c33.png", "קדמה")]


def xp_href(h):
    if h.startswith("sc:"):
        return sc_link(h[3:])
    return path(h)


def emblem():
    return ('<div class="emb" aria-hidden="true"><i class="r r1"></i><i class="r r2"></i>'
            '<img src="/emblem.png" width="560" height="512" alt=""></div>')


def clients_block(title="מוסדות שעובדים איתנו"):
    items = "".join('<li><img src="/clients/%s" alt="%s" loading="lazy"></li>' % (f, n) for f, n in LOGOS)
    return ('<section class="clients"><div class="wrap"><div class="sec-head"><h2 class="h2">%s</h2>'
            '<p class="lead">כפרי נוער, פנימיות, ישיבות, רשתות ועמותות. אלה חלק מיותר מ-250 המוסדות '
            'שעובדים עם המערכות שלנו כל יום.</p></div><ul class="logos">%s</ul></div></section>' % (title, items))


def fields_block():
    out = ""
    for h, p, link in EXPERTISE:
        a = '<a class="tl" href="%s"%s>%s</a>' % (xp_href(link[0]), ' rel="noopener"' if link[0].startswith("sc:") else "",
                                                  link[1]) if link else ""
        out += "<li><h3>%s</h3><p>%s</p>%s</li>" % (h, p, a)
    return ('<section class="sec" id="expertise"><div class="wrap">%s<ul class="fields">%s</ul>'
            '<p class="aside">התחום שלכם לא מופיע כאן? <a class="tl" href="%s">ספרו לנו מה לא עובד היום</a>, '
            'ונחזור אליכם עם כיוון לפתרון.</p></div></section>'
            % (head_sec("", "תחומי הפעילות שלנו",
                        "לאורך עשר שנים בנינו מערכות לתחומים שונים. בכל ארגון חוזרות אותן שאלות: מי עושה מה, מתי, "
                        "ומי צריך לדעת. לכן כל פרויקט חדש נשען על מה שלמדנו בקודמים."), out, path("contacts-he")))


def day_panel():
    tl = [("07:10", "דיווח נוכחות בוקר", "12 קבוצות דיווחו", '<span class="pill ok">281 מתוך 284</span>'),
          ("13:40", "מרכז למידה", "46 שיעורים היום, 3 ברשימת המתנה", ""),
          ("16:05", "יציאה הביתה", "18 חניכים יצאו באישור", '<span class="pill info">בשער: נבדק</span>'),
          ("19:30", "קריאת אחזקה", "מזגן בחדר 14, בניין ארז", '<span class="pill late">חשוב</span>'),
          ("22:00", "נוכחות לילה", "כל החניכים במקום", '<span class="pill ok">הושלם</span>')]
    items = "".join('<div class="ti"><div class="tt num">%s</div><div class="td"></div><div class="tc"><b>%s</b><span>%s</span>%s</div></div>'
                    % (t, b, s, ("<div>%s</div>" % p) if p else "") for t, b, s, p in tl)
    return ('<div class="panel-ui" aria-hidden="true"><div class="pu-top"><b>היום בכפר</b><small>יום שני <span class="num">12.10.2026</span></small></div>'
            '<div class="tl-day">%s</div></div>' % items)


def sc_band():
    return ('<section class="sec sc-band" id="products"><div class="wrap split"><div>'
            '<h2 class="h2">Smart Campus</h2>'
            '<p class="what">מערכת ניהול לפנימיות, כפרי נוער ומוסדות חינוך. המוצר המוביל של סוואוסופט.</p>'
            '<p style="margin-top:20px">נוכחות, תיק חניך, אישורי יציאה, בקרת שער, מרכז למידה ואחזקה במערכת אחת. '
            'ההנהלה רואה את כל המוסד, הצוות עובד מהנייד וההורים מעודכנים.</p>'
            '<p>מעל 250 מוסדות עובדים היום עם Smart Campus: כפרי נוער ופנימיות, ישיבות ואולפנות, מכינות, '
            'בתי ספר ורשויות מקומיות.</p>'
            '<div class="acts">%s<a class="tl" href="%s">עוד על Smart Campus</a></div></div>'
            '<div class="vis">%s</div></div></section>'
            % (btn(SC + "/", "לאתר Smart Campus", "sc", ext=True), path("smartcampus"), day_panel()))


def process_block():
    steps = "".join('<li><span class="n num">%d</span><h3>%s</h3><p>%s</p></li>' % (i, h, p)
                    for i, (h, p) in enumerate(PROCESS, start=1))
    return ('<section class="sec mist" id="process"><div class="wrap">%s<ol class="process">%s</ol></div></section>'
            % (head_sec("", "איך עובד פרויקט איתנו",
                        "לפני שכותבים שורת קוד, מבינים איך העבודה נראית היום ואיפה היא נתקעת. "
                        "כך נבנית מערכת שהצוות באמת משתמש בה."), steps))


def quotes_block():
    q = "".join('<figure class="quote"><blockquote>"%s"</blockquote><figcaption>'
                '<img src="/people/%s.jpg" width="64" height="64" alt="" loading="lazy">'
                '<span><b>%s</b><small>%s<br>%s</small></span></figcaption></figure>' % (t, img, n, r, o)
                for t, n, r, o, img in QUOTES)
    return ('<section class="sec"><div class="wrap">%s<div class="quotes">%s</div>'
            '<p class="more-link"><a class="tl" href="%s/" rel="noopener">לסרטוני הלקוחות באתר Smart Campus</a></p>'
            '</div></section>'
            % (head_sec("", "מה אומרים הלקוחות",
                        "מנהלים, מדריכים ורכזים שעובדים עם המערכות שלנו כל יום. הציטוטים לקוחים מסרטוני לקוחות "
                        "שפורסמו באתר Smart Campus."), q, SC))


def certs(lang="he"):
    c = [("iso-27001", "ISO/IEC 27001:2022", "מערכת ניהול אבטחת מידע" if lang == "he" else "Information security management"),
         ("iso-27799", "ISO 27799:2016", "מערכת ניהול אבטחת מידע רפואי" if lang == "he" else "Security of health information")]
    alt = "תעודת הסמכה" if lang == "he" else "Certificate"
    return '<div class="certs">%s</div>' % "".join(
        '<a class="cert" href="/certs/%s-%s.pdf" target="_blank" rel="noopener"><img src="/certs/%s-%s.jpg" width="495" height="700" '
        'alt="%s %s" loading="lazy"><span class="nw">%s</span><small>%s</small></a>'
        % (f, lang, f, lang, alt, t, t, d) for f, t, d in c)


def security_block():
    return ('<section class="sec dark" id="security"><div class="wrap split"><div>%s%s</div>%s</div></section>'
            % (head_sec("", "אבטחת מידע ותקנים",
                        "המערכות שלנו מחזיקות מידע רגיש על ילדים, עובדים ומשפחות, ולכן אבטחת המידע היא חלק מהמוצר "
                        "ולא תוספת. התעודות כאן הונפקו לסוואוסופט, ואפשר לפתוח כל אחת מהן."),
               ticks(["מוסמכים לתקני ISO 27001 ו-ISO 27799", "שרתי AWS באזור ישראל",
                      "הרשאות לפי תפקיד, לפי קבוצה ולפי מודול",
                      "תיעוד של כל צפייה ושל כל הורדה של מידע רגיש", "ספק מאושר של משרד החינוך"]),
               certs("he")))


def person_card():
    return ('<div class="person"><div class="who"><img src="/people/oleg.jpg" width="80" height="80" alt="אולג" loading="lazy">'
            '<span><b>אולג</b><span>מנכ״ל Smart Campus</span></span></div><dl>'
            '<div><dt>טלפון</dt><dd><a class="num" href="tel:%s">%s</a></dd></div>'
            '<div><dt>מייל</dt><dd><a href="mailto:%s">%s</a></dd></div>'
            '<div><dt>כתובת</dt><dd>%s, %s</dd></div></dl></div>'
            % (C["tel"], C["phone"], C["email"], C["email"], C["street_he"], C["city_he"]))


def contact_block():
    return ('<section class="sec mist" id="contact"><div class="wrap contact"><div>'
            '<h2 class="h2">דברו איתנו</h2>'
            '<p class="lead">ספרו לנו על הארגון ועל מה שלא עובד היום. שיחה קצרה מספיקה כדי להבין אם ואיך '
            'אנחנו יכולים לעזור.</p>'
            '<div class="acts"><a class="btn pri" href="tel:%s">חייגו <span class="num">%s</span></a>'
            '<a class="tl" href="mailto:%s">או כתבו לנו במייל</a></div></div>%s</div></section>'
            % (C["tel"], C["phone"], C["email"], person_card()))


def home():
    body = ('<section class="hero home"><div class="wrap"><div>'
            '<h1>תוכנה שעושה סדר<br>בארגונים מורכבים</h1>'
            '<p class="sub">סוואוסופט היא חברת תוכנה מירושלים. מאז 2016 אנחנו מאפיינים, מפתחים ומפעילים מערכות '
            'שמנהלות את העבודה היומיומית של ארגונים: מוסדות חינוך ופנימיות, אבטחה ובקרת כניסה, אחזקה, '
            'מוקדי שירות וצוותי שטח.</p>'
            '<div class="acts"><a class="btn light" href="%s">לתיאום שיחה</a>'
            '<a class="tl" href="tel:%s">או חייגו <span class="num">%s</span></a></div></div>'
            '<div class="vis">%s</div></div>'
            '<div class="wrap reg"><dl class="register">'
            '<div><dt>נוסדה</dt><dd><span class="num">2016</span>, ירושלים</dd></div>'
            '<div><dt>לקוחות</dt><dd>מעל <span class="num">250</span> מוסדות</dd></div>'
            '<div><dt>אבטחת מידע</dt><dd>ISO 27001, ISO 27799</dd></div>'
            '<div><dt>משרד החינוך</dt><dd>ספק מאושר</dd></div>'
            '</dl></div></section>'
            % (path("contacts-he"), C["tel"], C["phone"], emblem()))
    body += clients_block()
    body += fields_block()
    body += sc_band()
    body += process_block()
    body += quotes_block()
    body += security_block()
    body += ('<section class="sec"><div class="wrap">%s%s</div></section>'
             % (head_sec("", "Smart Campus לפי נושא",
                         "כל עמוד מסביר איך Smart Campus עונה על צורך אחד, עם קישור לפרטים המלאים באתר המוצר."),
                topic_list()))
    body += contact_block()
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "Sveosoft",
           "alternateName": ["סוואוסופט", "SVEOSOFT"], "url": SITE + "/", "logo": SITE + "/logo.png",
           "foundingDate": "2016", "email": C["email"], "telephone": C["phone_intl"],
           "address": {"@type": "PostalAddress", "streetAddress": C["street_he"], "addressLocality": C["city_he"],
                       "addressCountry": "IL"},
           "knowsAbout": [x[0] for x in EXPERTISE],
           "brand": {"@type": "Brand", "name": "Smart Campus", "url": SC + "/"},
           "sameAs": ["https://www.facebook.com/sveosoft/"]},
          {"@context": "https://schema.org", "@type": "WebSite", "name": "Sveosoft", "url": SITE + "/",
           "inLanguage": "he"}]
    return dict(slug="index", lang="he", alt=[("he", "index"), ("en", "en")],
                title="Sveosoft | פתרונות תוכנה ואוטומציה של תהליכים עסקיים",
                desc="סוואוסופט מפתחת ומפעילה מערכות תוכנה לארגונים מאז 2016: מוסדות חינוך, אבטחה ובקרת כניסה, "
                     "אחזקה, מוקדי שירות ואוטומציה של תהליכים. ISO 27001.",
                body=body, ld=ld)


def smartcampus():
    mods = [("check", "נוכחות"), ("door", "אישורי יציאה"), ("file", "תיק חניך"), ("qr", "בקרת שער"),
            ("book", "מרכז למידה"), ("users", "קבוצות וחדרים"), ("wrench", "אחזקה"), ("form", "טפסים"),
            ("home", "הורים")]
    tiles = "".join('<div class="tile">%s%s</div>' % (icon(i), t) for i, t in mods)
    visual = '<div class="tiles" aria-hidden="true">%s</div>' % tiles
    body = hero("Smart Campus, מבית סוואוסופט",
                "Smart Campus: מערכת ניהול לכפרי נוער ופנימיות",
                "המוצר הראשון של סוואוסופט. מערכת ענן אחת שמחברת את ההנהלה, הצוות החינוכי, הביטחון, האחזקה וההורים, "
                "כך שכל אחד רואה בדיוק את מה שהוא צריך.",
                btn(SC + "/", "לאתר Smart Campus", "sc", ext=True) + btn(DEMO, "תיאום הדגמה", "ghost", ext=True),
                visual, light=False, crumb=crumbs((None, "Smart Campus")))
    items = [
        ("check", "נוכחות", "דיווח מהנייד לפי תבניות: נוכח, איחור או חסר עם סיבה, וסיכום שמגיע להנהלה.", path("דיווח-נוכחות")),
        ("door", "אישורי יציאה", "אישור דיגיטלי שהמאבטח רואה בשער, בקשות יציאה מההורים ומעקב אחרי מי שלא חזר בזמן.", sc_link("exit-approvals")),
        ("file", "תיק חניך", "כל המידע על החניך במקום אחד: נוכחות, יציאות, תיעוד, תוכנית אישית ולוח חכם.", path("מערכת-ניהול-חניכים")),
        ("qr", "בקרת שער", "קוד QR אישי שמתחלף כל 15 שניות, עמדת מאבטח ולוח בקרה לקב״ט.", sc_link("security")),
        ("book", "מרכז למידה וחוגים", "לוח יומי לפי מורה, שיבוץ חניכים, רשימת המתנה, תזכורות ודוח שעות.", path("מרכזלמידה")),
        ("users", "קבוצות, חדרים ומיטות", "לוח קבוצות, שיבוץ לחדרים לפי מיטות ומעבר שנה בלחיצה.", sc_link("groups")),
        ("wrench", "אחזקה", "קריאות לפי דחיפות, מבצע לפי סוג המשימה, ואישור של המדווח כשהתקלה תוקנה.", sc_link("maintenance")),
        ("form", "טפסים ושאלונים", "טופס חדש בעזרת AI או ידנית, עם מועד אחרון, תזכורות ותשובות לפי חניך.", sc_link("forms")),
        ("home", "אפליקציית הורים", "ההורים רואים נוכחות, מערכת שעות ואישורי יציאה, ושולחים בקשת יציאה מהנייד.", sc_link("parents")),
    ]
    cards = "".join(card(i, h, p, href) for i, h, p, href in items)
    body += ('<section class="sec"><div class="wrap">%s<div class="grid g3">%s</div></div></section>'
             % (head_sec("מה יש במערכת", "כל המוסד במערכת אחת",
                         "כל מודול עובד לבד, והכוח האמיתי בחיבור ביניהם: יציאה שאושרה מופיעה בשער, בנוכחות ובתיק החניך."),
                cards))
    who = [("מערכת-ניהול-כפרי-נוער-ופנימיות", "כפרי נוער"), ("פנימיה", "פנימיות"),
           (sc_link("yeshivot-ulpanot"), "ישיבות ואולפנות"), (sc_link("mechinot"), "מכינות קדם צבאיות"),
           ("ניהול-מוסדות-חינוך", "רשתות ורשויות מקומיות"), (sc_link("schools"), "בתי ספר")]
    chips = "".join('<a class="topic rv" href="%s"%s><span class="tn">%s</span><span><b>%s</b></span></a>'
                    % (h if h.startswith("http") else path(h), ' rel="noopener"' if h.startswith("http") else "",
                       icon("building"), t) for h, t in who)
    body += ('<section class="sec white"><div class="wrap">%s<div class="topics">%s</div></div></section>'
             % (head_sec("למי זה מתאים", "נבנה למוסדות שהחניכים חיים בהם"), chips))
    body += '<section class="sec dark"><div class="wrap">%s%s</div></section>' % (
        head_sec("למה Smart Campus", "מוצר של חברה שמתמחה בו"), FACTS)
    q = [("מי מפתח את Smart Campus?",
          "סוואוסופט (Sveosoft), חברת תוכנה מירושלים שהוקמה בשנת 2016. Smart Campus הוא המוצר הראשון של החברה."),
         ("איפה נשמר המידע?",
          "בשרתי AWS בישראל, עם הרשאות לפי תפקיד. החברה מוסמכת לתקני ISO 27001 ו-ISO 27799."),
         ("איך מתחילים לעבוד עם Smart Campus?",
          "מתאמים הדגמה באתר Smart Campus, ובונים יחד תוכנית הטמעה שמתאימה למוסד: אילו מודולים, באיזה סדר ומי מהצוות מתחיל."),
         ("איפה אפשר לקרוא על כל מודול בפירוט?",
          "באתר Smart Campus יש עמוד לכל מודול, מדריכים וסרטונים. הקישורים בעמוד הזה מובילים אליהם.")]
    body += faq(q)
    body += cta("רוצים לראות את Smart Campus בפעולה?", "בהדגמה נראה את המערכת על הנתונים והתהליכים של מוסד כמו שלכם.",
                SC_BTNS.replace("btn alt", "btn ghost"))
    ld = [{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Smart Campus",
           "applicationCategory": "BusinessApplication", "operatingSystem": "Web, iOS, Android",
           "url": SC + "/", "inLanguage": ["he", "en", "ru"], "publisher": ORG,
           "description": "מערכת ניהול ובקרה לכפרי נוער, פנימיות ומוסדות חינוך."},
          bc_ld([("smartcampus", "Smart Campus")]), faq_ld(q)]
    return dict(slug="smartcampus", lang="he", title="Smart Campus | מערכת ניהול לכפרי נוער ופנימיות",
                desc="Smart Campus של סוואוסופט: מערכת ניהול ובקרה לכפרי נוער, פנימיות ומוסדות חינוך. "
                     "נוכחות חניכים, אישורי יציאה, תיק חניך, בקרת שער ואחזקה.",
                body=body, ld=ld)


def kfar_noar():
    tl = [("07:10", "דיווח נוכחות בוקר", "12 קבוצות דיווחו", '<span class="pill ok">281 מתוך 284</span>'),
          ("13:40", "מרכז למידה", "46 שיעורים היום, 3 ברשימת המתנה", ""),
          ("16:05", "יציאה הביתה", "18 חניכים יצאו באישור", '<span class="pill info">בשער: נבדק</span>'),
          ("19:30", "קריאת אחזקה", "מזגן בחדר 14, בניין ארז", '<span class="pill late">חשוב</span>'),
          ("22:00", "נוכחות לילה", "כל החניכים במקום", '<span class="pill ok">הושלם</span>')]
    items = "".join('<div class="ti"><div class="tt num">%s</div><div class="td"></div><div class="tc"><b>%s</b><span>%s</span>%s</div></div>'
                    % (t, b, s, ("<div>%s</div>" % p) if p else "") for t, b, s, p in tl)
    visual = ('<div class="panel-ui"><div class="pu-top"><b>היום בכפר</b><small>יום שני <span class="num">12.10.2026</span></small></div>'
              '<div class="tl-day">%s</div></div>' % items)
    body = hero("Smart Campus לכפרי נוער",
                "מערכת ניהול לכפרי נוער ופנימיות",
                "כפר נוער הוא עיר קטנה: בית ספר, פנימייה, חוגים, שער, מטבח ואחזקה. Smart Campus מחבר את כולם "
                "למערכת אחת, כך שההנהלה רואה את התמונה המלאה והצוות עובד מהנייד.",
                SC_BTNS, visual, crumb=crumbs((path("smartcampus"), "Smart Campus"), (None, "כפרי נוער ופנימיות")))
    steps = [
        ("בוקר: נוכחות לפי קבוצות", "כל מדריך מסמן את הקבוצה שלו מהנייד. ההנהלה רואה מי במקום, מי איחר ומי חסר, ולמה."),
        ("צהריים: מרכז למידה וחוגים", "המורים רואים מי משובץ אצלם ומסמנים נוכחות. חניך שלא הגיע? המדריכים שלו מקבלים הודעה."),
        ("אחר הצהריים: יציאות", "אישור יציאה דיגיטלי, לפעמים לפי בקשה של ההורים. המאבטח בשער רואה אותו מיד."),
        ("ערב: אחזקה ובניינים", "קריאה נפתחת מהנייד עם תמונה, מגיעה לאיש המקצוע הנכון, ונסגרת רק כשהמדווח מאשר."),
        ("לילה: כולם בפנים?", "נוכחות לילה, ומי שאישור היציאה שלו הסתיים מסומן באדום עד שהוא חוזר."),
    ]
    st = "".join('<div class="step rv"><div><h3>%s</h3><p>%s</p></div></div>' % s for s in steps)
    body += ('<section class="sec"><div class="wrap split"><div>%s</div><div class="steps">%s</div></div></section>'
             % (head_sec("יום אחד בכפר", "יום בכפר נוער, מהבוקר ועד הלילה",
                         "במקום קבוצות וואטסאפ, טבלאות ודפים על הקיר, כל מה שקורה בכפר נרשם במקום אחד, "
                         "ומי שצריך לדעת יודע."), st))
    body += ('<section class="sec white"><div class="wrap">%s<div class="grid g3">%s%s%s%s%s%s</div></div></section>'
             % (head_sec("לכל תפקיד בכפר", "כל אחד רואה את מה שרלוונטי לו"),
                card("chart", "מנהל הכפר", "לוח בקרה של כל הכפר: נוכחות, יציאות, איחורים, אירועים חריגים וקריאות פתוחות."),
                card("home", "רכז הפנימייה", "תמונת מצב של הבניינים והקבוצות, ומי מהחניכים לא קיבל תשומת לב כבר כמה שבועות."),
                card("people", "מדריך", "הקבוצה שלו בנייד: נוכחות, אישורי יציאה, תיעוד שיחות ותיק החניך."),
                card("shield", "קב״ט ומאבטחים", "מי בפנים ומי בחוץ, אישורים בתוקף, מבקרים צפויים וחריגות שדורשות טיפול."),
                card("wrench", "אחזקה", "קריאות לפי דחיפות ולפי מיקום, עם תמונה, ואישור של המדווח בסוף."),
                card("phone", "הורים", "נוכחות, מערכת שעות ואישורי יציאה של הילד, ובקשת יציאה ישירות מהנייד.")))
    body += ('<section class="sec"><div class="wrap">%s<div class="grid g3">%s%s%s</div></div></section>'
             % (head_sec("עוד נושאים", "להעמיק בנושא מסוים"),
                card("home", "מערכת ניהול פנימיה", "חמש שאלות שכל מנהל פנימייה צריך לדעת לענות עליהן.", path("פנימיה")),
                card("check", "דיווח נוכחות חניכים", "איך נראה דיווח נוכחות מהנייד, ומה ההנהלה מקבלת.", path("דיווח-נוכחות")),
                card("users", "צוותים בכפר", "מה רואה ועושה כל תפקיד במערכת.", path("צוותים-של-כפרי-נוער-ופנימיות"))))
    q = [("האם המערכת מתאימה גם לכפר נוער עם בית ספר משלו?",
          "כן. Smart Campus מחבר בין הפנימייה, בית הספר, מרכז הלמידה והחוגים, כך שחניך שנעדר משיעור מופיע גם אצל המדריכים שלו."),
         ("מה קורה בשער?",
          "לכל חניך יש קוד QR אישי שמתחלף כל 15 שניות. המאבטח רואה מיד אם יש אישור יציאה בתוקף, והיציאה והחזרה נרשמות."),
         ("כמה מוסדות עובדים עם Smart Campus?", "מעל 250 מוסדות: כפרי נוער, פנימיות, ישיבות, אולפנות, מכינות ובתי ספר.")]
    body += faq(q)
    body += cta("רוצים לראות איך זה נראה בכפר שלכם?", "נראה את המערכת על התהליכים של כפר נוער, מהבוקר ועד הלילה.",
                SC_BTNS.replace("btn alt", "btn ghost"))
    return dict(slug="מערכת-ניהול-כפרי-נוער-ופנימיות", lang="he",
                title="מערכת ניהול כפרי נוער ופנימיות | Smart Campus",
                desc="כך נראה יום בכפר נוער עם Smart Campus: נוכחות, מרכז למידה, אישורי יציאה, שער ואחזקה "
                     "במערכת אחת. מבית סוואוסופט.",
                body=body, ld=[bc_ld([("smartcampus", "Smart Campus"),
                                      ("מערכת-ניהול-כפרי-נוער-ופנימיות", "מערכת ניהול כפרי נוער ופנימיות")]), faq_ld(q)])


def pnimia():
    visual = ('<div class="panel-ui"><div class="pu-top"><b>תמונת מצב: הפנימייה</b><small>יום חמישי <span class="num">21:40</span></small></div>'
              '<div class="kpis"><div class="kpi"><b class="num">281</b><span>מתוך 284 במוסד</span></div>'
              '<div class="kpi"><b class="num" style="color:#0656B5">2</b><span>בחוץ באישור</span></div>'
              '<div class="kpi"><b class="num" style="color:#B3282B">1</b><span>האישור הסתיים</span></div></div>'
              '<div style="margin-top:12px">%s%s%s</div>'
              '<div class="rowi" style="margin-top:8px"><span class="av" style="background:#5E6878">!</span>'
              '<span class="nm">4 חניכים בלי תיעוד בתיק<small>יותר משלושה שבועות</small></span><span class="pill late">לבדיקה</span></div></div>'
              % (person(0, "איתי שמש", "קבוצת ארז, חזר מהבית", '<span class="pill ok">במוסד</span>'),
                 person(2, "שירה גולן", "קבוצת אלון, ביקור רופא", '<span class="pill info">עד 22:30</span>', "blue"),
                 person(3, "עומר חדד", "קבוצת תמר, הסתיים ב-21:00", '<span class="pill bad">באיחור</span>', "red")))
    body = hero("Smart Campus לפנימיות", "מערכת ניהול פנימיה",
                "מנהל פנימייה צריך לדעת בכל רגע מה קורה עם כל חניך, בלי להתקשר לחמישה אנשים. "
                "כך Smart Campus עונה על השאלות שחוזרות כל יום.",
                SC_BTNS, visual, crumb=crumbs((path("smartcampus"), "Smart Campus"), (None, "מערכת ניהול פנימיה")))
    qs = [
        ("כמה חניכים נמצאים עכשיו בפנימייה?",
         "המספר מתעדכן לבד: מהנוכחות, מאישורי היציאה ומהסריקות בשער. רואים מי בפנים, מי בחוץ באישור ומי היה צריך כבר לחזור."),
        ("מי יצא ולא חזר בזמן?",
         "כשאישור יציאה מסתיים והחניך עוד לא חזר, השורה שלו נצבעת באדום. המדריך התורן רואה את זה מיד, ויכול להתקשר להורים מתוך המערכת."),
        ("האם כל המדריכים עשו שיחות אישיות?",
         "כל שיחה, דיווח או חוות דעת נשמרים בתיק החניך. המערכת מסמנת חניכים שאין עליהם שום תיעוד יותר משלושה שבועות, כדי ששום ילד לא ייפול בין הכיסאות."),
        ("מי נשאר בשבת?",
         "שולחים בקשה לדווח ״צפי נשארי שבת״, וכל מדריך ממלא לקבוצה שלו. מהדוח פותחים קבוצת שבת, ולמדריך התורן נותנים הרשאה לנוכחות ולאישורי יציאה בלבד."),
        ("איפה ישן כל חניך?",
         "שיבוץ לחדרים לפי מספר המיטות, בגרירה. רואים מי עוד לא שובץ, כמה מקומות פנויים בכל בניין ואת התפוסה של כל הפנימייה."),
    ]
    qa = "".join('<div class="q rv"><div><div class="qn">שאלה <span class="num">%d</span></div><h3>%s</h3></div><p>%s</p></div>'
                 % (i + 1, q, a) for i, (q, a) in enumerate(qs))
    body += ('<section class="sec"><div class="wrap">%s<div class="qa">%s</div></div></section>'
             % (head_sec("חמש שאלות", "חמש שאלות שמנהל פנימייה שואל כל יום"), qa))
    body += ('<section class="sec white"><div class="wrap split"><div>%s%s</div><div class="grid g2">%s%s%s%s</div></div></section>'
             % (head_sec("מה עוד", "מה עוד מקבלת הפנימייה"),
                ticks(["תיק חניך עם לוח חכם ומדד שינויי התנהגות", "אישורי יציאה ובקשות מההורים",
                       "דיווח נוכחות לפי תבניות, עם תזכורות", "קריאות אחזקה לפי חדר ובניין",
                       "טפסים ושאלונים שנשמרים בתיק החניך", "הרשאות לפי תפקיד, ותיעוד של כל צפייה"]),
                card("file", "תיק חניך", "כל המידע על החניך במקום אחד.", path("מערכת-ניהול-חניכים")),
                card("check", "דיווח נוכחות", "מהנייד, לפי קבוצות.", path("דיווח-נוכחות")),
                card("door", "אישורי יציאה", "מהבקשה ועד השער.", sc_link("exit-approvals")),
                card("wrench", "אחזקה", "קריאות לפי דחיפות.", sc_link("maintenance"))))
    q = [("האם המערכת מתאימה לפנימייה בתוך כפר נוער וגם לפנימייה עצמאית?",
          "כן. בכפר נוער הפנימייה מחוברת גם לבית הספר ולמרכז הלמידה; בפנימייה עצמאית עובדים רק עם המודולים שצריך."),
         ("מי רואה את המידע על החניכים?",
          "כל איש צוות רואה את החניכים שבאחריותו, לפי ההרשאות שהמוסד קבע. כל צפייה וכל הורדה של מידע מתועדות."),
         ("האם ההורים מעורבים?",
          "ההורים רואים באפליקציה את הנוכחות, מערכת השעות ואישורי היציאה של הילד, ויכולים לבקש יציאה. את התיעוד ואת המידע הטיפולי הם לא רואים.")]
    body += faq(q)
    body += cta("רוצים תמונת מצב כזאת לפנימייה שלכם?", "נראה בהדגמה איך זה עובד על הקבוצות והבניינים שלכם.",
                SC_BTNS.replace("btn alt", "btn ghost"))
    return dict(slug="פנימיה", lang="he", title="מערכת ניהול פנימיה | Smart Campus",
                desc="מערכת ניהול פנימיה: תמונת מצב של כל החניכים, יציאות וחזרות, שיחות אישיות מתועדות, "
                     "שבתות ושיבוץ לחדרים. Smart Campus מבית סוואוסופט.",
                body=body, ld=[bc_ld([("smartcampus", "Smart Campus"), ("פנימיה", "מערכת ניהול פנימיה")]), faq_ld(q)])


def merkaz_lemida():
    def lsn(cls, h, t, meta):
        return '<div class="lsn %s"><b>%s</b><span class="num">%s</span><div class="meta"><span>%s</span></div></div>' % (cls, h, t, meta)
    visual = ('<div class="panel-ui"><div class="pu-top"><b>מרכז הלמידה, לוח יומי</b><small>יום שלישי <span class="num">13.10.2026</span></small></div>'
              '<div class="board"><div class="bcol"><div class="bh">נועה<small>מתמטיקה</small></div>%s%s</div>'
              '<div class="bcol"><div class="bh">אורי<small>אנגלית</small></div>%s%s</div>'
              '<div class="bcol"><div class="bh">דנה<small>לשון</small></div>%s%s</div></div>'
              '<div class="rowi" style="margin-top:12px"><span class="av" style="background:#E2793B">3</span>'
              '<span class="nm">רשימת המתנה<small>אנגלית, הקבצה א</small></span><span class="pill late">לשבץ</span></div></div>'
              % (lsn("", "הקבצה א", "14:00–14:45", "6 מתוך 6"), lsn("", "בגרות", "15:00–16:00", "4 מתוך 5"),
                 lsn("c2", "הקבצה א", "14:00–14:45", "8 מתוך 8"), lsn("c2", "שיחה", "16:15–17:00", "5 מתוך 8"),
                 lsn("c3", "הבנת הנקרא", "14:45–15:30", "7 מתוך 8"), lsn("c3", "חיבור", "16:00–16:45", "3 מתוך 6")))
    body = hero("Smart Campus למרכזי למידה", "ניהול מרכז למידה",
                "מרכז למידה עובד אחר הצהריים, עם מורים שמגיעים לשעתיים וחניכים שעוברים בין שיעורים. "
                "המערכת דואגת שכולם יודעים מי איפה, ושאף חניך לא נעלם בדרך.",
                SC_BTNS, visual, crumb=crumbs((path("smartcampus"), "Smart Campus"), (None, "ניהול מרכז למידה")))
    steps = [
        ("בונים את הלוח", "שיעור חדש: מורה, מקצוע, שיעור חד פעמי או קבוע מתאריך עד תאריך, שעות, מקום ומספר מקומות."),
        ("משבצים חניכים", "גוררים חניכים מרשימת הנרשמים. המערכת מזהירה כשחניך כבר משובץ באותה שעה, ומי שלא נכנס עובר לרשימת המתנה."),
        ("כולם יודעים מה המערכת שלהם", "יום לפני, המורה והחניך מקבלים את מערכת השעות. חצי שעה לפני כל שיעור, החניך מקבל תזכורת."),
        ("המורה מסמן נוכחות", "מכל מכשיר. חניך שלא הגיע? המדריכים שלו בפנימייה מקבלים הודעה. חניך שיצא באישור מסומן כבר אצל המורה."),
        ("שעות ושכר", "לכל מורה מקצועות ותעריף. טבלת השעות לפי ימים עוברת אישור, ומשם לדוח שכר ולאקסל."),
    ]
    st = "".join('<div class="step rv"><div><h3>%s</h3><p>%s</p></div></div>' % s for s in steps)
    body += ('<section class="sec"><div class="wrap split"><div>%s</div><div class="steps">%s</div></div></section>'
             % (head_sec("איך זה עובד", "מהלוח היומי ועד דוח השכר",
                         "רכזת מרכז הלמידה בונה את הלוח פעם אחת. אחרי זה המערכת שולחת, מזכירה, מעדכנת ומסכמת."), st))
    body += ('<section class="sec white"><div class="wrap">%s<div class="grid g3">%s%s%s</div></div></section>'
             % (head_sec("למי זה עוזר", "כל מי שקשור למרכז הלמידה"),
                card("people", "רכזת מרכז הלמידה", "לוח אחד לכל המורים, שיבוץ בגרירה, רשימת המתנה ודוח שעות מוכן לשכר."),
                card("book", "מורים ומדריכי חוגים", "רואים מי משובץ אצלם, מסמנים נוכחות מהנייד ומבטלים שיעור עם סיבה, והחניכים מקבלים הודעה."),
                card("home", "מדריכי הפנימייה וההורים", "המדריכים יודעים מי לא הגיע לשיעור. ההורים רואים את הנוכחות במרכז הלמידה.")))
    q = [("אפשר לנהל גם חוגים ומרכז מוזיקה?",
          "כן. חוגים עובדים באותה צורה, עם רכזת חוגים ומדריכי חוגים. אפשר להוסיף עוד מרכזים, כמו מרכז מוזיקה או חווה, דרך ההגדרות."),
         ("האם מרכז הלמידה יכול להיות ממומן?",
          "מרכז הלמידה במערכת יכול להיות ממומן מתקציב מרכזי הלמידה של משרד החינוך."),
         ("מה רואה החניך?", "החניך רואה את מערכת השעות שלו ואת הנוכחות שלו, ומקבל תזכורת לפני כל שיעור.")]
    body += faq(q)
    body += cta("רוצים לראות את מרכז הלמידה בפעולה?", "באתר Smart Campus יש עמוד מלא על מרכז הלמידה, עם סרטון.",
                btn(sc_link("learning-center"), "מרכז הלמידה באתר Smart Campus", "sc", ext=True) +
                btn(DEMO, "תיאום הדגמה", "ghost", ext=True))
    return dict(slug="מרכזלמידה", lang="he", title="ניהול מרכז למידה | Smart Campus",
                desc="ניהול מרכז למידה: לוח שיעורים לפי מורה, שיבוץ חניכים, רשימת המתנה, נוכחות מהנייד, "
                     "תזכורות ודוח שעות למורים. Smart Campus מבית סוואוסופט.",
                body=body, ld=[bc_ld([("smartcampus", "Smart Campus"), ("מרכזלמידה", "ניהול מרכז למידה")]), faq_ld(q)])


def nochechut():
    rows = (person(0, "יונתן כהן", "", '<span class="pill ok">נוכח</span>') +
            person(1, "מאיה לוי", "הגיעה ב-08:12", '<span class="pill late">איחור</span>') +
            person(2, "אדם פרץ", "סיבה: מחלה", '<span class="pill bad">חסר</span>') +
            person(3, "נועה בן דוד", "יצאה באישור עד 18:00", '<span class="pill info">בחוץ</span>', "blue") +
            person(4, "רועי מזרחי", "", '<span class="pill ok">נוכח</span>') +
            person(5, "ליה אברהם", "", '<span class="pill ok">נוכח</span>'))
    visual = ('<div class="phone" aria-hidden="true"><div class="scr"><div class="bar"><i></i></div>'
              '<div class="pu-top"><b>נוכחות בוקר, קבוצת ארז</b><small class="num">07:10</small></div>%s'
              '<div class="rowi" style="margin-top:10px;justify-content:center;background:#0A6BD6;border-color:#0A6BD6;color:#fff;font-weight:700">שליחת הדיווח</div>'
              '</div></div>' % rows)
    body = hero("Smart Campus, נוכחות", "דיווח נוכחות חניכים ותלמידים מהנייד",
                "במקום דף על הקיר ותמונה בוואטסאפ: המדריך מסמן נוכחות מהנייד בתוך דקה, וההנהלה רואה את התמונה של כל המוסד.",
                SC_BTNS, visual, crumb=crumbs((path("smartcampus"), "Smart Campus"), (None, "דיווח נוכחות")))
    steps = [
        ("מגדירים תבנית פעם אחת", "שעה, ימים, קבוצות, מי מדווח ומי מקבל את הסיכום. אפשר להוסיף שאלות פתיחה, למשל מצב רוח או ארוחת בוקר."),
        ("המדריך מסמן", "נוכח, איחור או חסר, עם סיבה והערה. איחור נספר כנוכחות. אפשר לשמור טיוטה ולהשלים אחר כך."),
        ("המערכת מזכירה", "מי שעוד לא דיווח מקבל תזכורת, כך שהסיכום מגיע בזמן."),
        ("ההנהלה מקבלת סיכום", "כל הקבוצות בדוח אחד, עם סינון לפי חסרים או הערות חשובות, הדפסה וייצוא לאקסל."),
    ]
    st = "".join('<div class="step rv"><div><h3>%s</h3><p>%s</p></div></div>' % s for s in steps)
    body += ('<section class="sec"><div class="wrap split"><div>%s</div><div class="steps">%s</div></div></section>'
             % (head_sec("איך זה עובד", "איך עובד דיווח הנוכחות"), st))
    body += ('<section class="sec white"><div class="wrap split rev"><div>%s%s</div><div class="panel-ui rv">%s%s%s</div></div></section>'
             % (head_sec("מחובר לשאר המערכת", "הנוכחות יודעת מה קרה ביציאות",
                         "דיווח נוכחות ב Smart Campus לא עומד לבד. הוא מחובר לאישורי היציאה, לשער ולתיק החניך."),
                ticks(["שורה כחולה: החניך בחוץ באישור יציאה בתוקף", "שורה אדומה: האישור הסתיים והחניך עוד לא חזר",
                       "״סימון כניסה״ ישירות מהדוח, לחניך שחזר", "הערות של כמה אנשי צוות מצטרפות לתיק החניך"]),
                person(3, "נועה בן דוד", "אישור יציאה עד 18:00", '<span class="pill info">בחוץ באישור</span>', "blue"),
                person(2, "עומר חדד", "האישור הסתיים ב-17:00", '<span class="pill bad">לא חזר</span>', "red"),
                person(4, "רועי מזרחי", "חזר מאישור, סומן מהדוח", '<span class="pill ok">סימון כניסה</span>')))
    q = [("האם אפשר לדווח נוכחות גם בבית הספר ובחוגים?",
          "כן. יש דיווח נוכחות כללי לפי תבניות, ונוכחות נפרדת במרכז הלמידה, בחוגים ובמרכזים נוספים. הכל מגיע לתיק החניך."),
         ("מה קורה כשחניך חסר?", "המדריך בוחר סיבה ויכול להוסיף הערה. הערה שמסומנת כחשובה בולטת בסיכום ומגיעה לתיק החניך."),
         ("אפשר לייצא את הנתונים?", "כן. הסיכום מודפס או מיוצא לאקסל, ואפשר לסנן לפי חסרים או הערות.")]
    body += faq(q)
    body += cta("רוצים לראות את דיווח הנוכחות?", "באתר Smart Campus יש עמוד מלא על מודול הנוכחות.",
                btn(sc_link("attendance"), "הנוכחות באתר Smart Campus", "sc", ext=True) +
                btn(DEMO, "תיאום הדגמה", "ghost", ext=True))
    return dict(slug="דיווח-נוכחות", lang="he", title="דיווח נוכחות חניכים ותלמידים | Smart Campus",
                desc="דיווח נוכחות חניכים ותלמידים מהנייד: תבניות, נוכח, איחור או חסר עם סיבה, תזכורות וסיכום "
                     "להנהלה עם ייצוא לאקסל. מבית סוואוסופט.",
                body=body, ld=[bc_ld([("smartcampus", "Smart Campus"), ("דיווח-נוכחות", "דיווח נוכחות חניכים ותלמידים")]), faq_ld(q)])


def chanichim():
    visual = ('<div class="panel-ui"><div class="sf-head"><div class="sf-ph">תא</div><div><b style="font-size:17px">תמר אלון</b>'
              '<div style="color:var(--muted);font-size:13px">שכבה י׳, קבוצת אלון, בניין ארז, חדר 12</div></div>'
              '<span class="pill ok" style="margin-inline-start:auto">במוסד</span></div>'
              '<div class="sf-tabs"><span class="on">לוח חכם</span><span>פרטים אישיים</span><span>נוכחות</span>'
              '<span>אישורי יציאה</span><span>תיעוד</span></div>'
              '<div class="idx"><div><div style="font-size:13px;color:#1E7A39;font-weight:700">מדד שינויי התנהגות</div>'
              '<div style="font-size:12.5px;color:var(--muted)">לפי כל הנתונים במערכת</div></div><b class="num">28%</b>'
              '<span class="pill ok">נמוך</span></div>'
              '<div style="margin-top:12px;font-size:13px;font-weight:700">נוכחות בשבועות האחרונים</div>'
              '<div class="bars"><i style="height:90%"></i><i style="height:95%"></i><i class="l" style="height:60%"></i>'
              '<i style="height:92%"></i><i style="height:88%"></i><i class="a" style="height:35%"></i><i style="height:96%"></i>'
              '<i style="height:93%"></i></div>'
              '<div class="rowi" style="margin-top:12px"><span class="av" style="background:#9B7BF7">AI</span>'
              '<span class="nm">סיכום AI<small>נוכחות סדירה, איחור אחד בחזרה מהבית</small></span></div></div>')
    body = hero("Smart Campus, ניהול חניכים", "מערכת ניהול חניכים",
                "כל מה שהצוות יודע על חניך, מכל חלקי המערכת, מתכנס לתיק אחד. כך אף חניך לא נופל בין הכיסאות.",
                SC_BTNS, visual, crumb=crumbs((path("smartcampus"), "Smart Campus"), (None, "מערכת ניהול חניכים")))
    body += ('<section class="sec"><div class="wrap">%s<div class="grid g3">%s%s%s%s%s%s</div></div></section>'
             % (head_sec("מה יש בתיק", "מה יש בתיק החניך"),
                card("people", "פרטים אישיים ומשפחה", "פרטי קשר, מסמכים, בריאות, לימודים ורקע משפחתי, כולל מסמכי החובה שהמוסד קובע."),
                card("check", "נוכחות", "נוכחות כללית, במרכז הלמידה, בחוגים ובמרכזים נוספים, עם ייצוא לאקסל או PDF."),
                card("door", "אישורי יציאה", "כל היציאות והחזרות, עם שעות, יעד ומי אישר."),
                card("form", "תיעוד", "שיחות אישיות, ביקורי בית, אירועים חריגים, חוות דעת וכל טופס שהמוסד בנה."),
                card("clock", "מערכת שעות", "מערכת שבועית ויומית, מבית הספר ועד החוגים."),
                card("users", "אחראים", "אנשי הצוות שאחראים על החניך, עם טלפון, וואטסאפ ומייל.")))
    body += ('<section class="sec white"><div class="wrap split"><div>%s%s</div><div class="grid g2">%s%s</div></div></section>'
             % (head_sec("הלוח החכם", "תמונת מצב של חניך, בלי לחפש",
                         "הלוח החכם מרכז את מה שחשוב עכשיו: סיכום AI, מדד שינויי התנהגות, טפסים שמחכים למילוי והאירועים האחרונים."),
                ticks(["מדד שינויי התנהגות בשלוש רמות: נמוך, בינוני וגבוה", "המדד הוא כלי עזר ולא אבחנה, ואינו מחליף את שיקול הדעת של הצוות",
                       "חניכים בלי תיעוד בתיק יותר משלושה שבועות מסומנים", "ייצוא הלוח ל PDF"]),
                card("users", "קבוצות וחדרים", "לוח קבוצות, שיבוץ לחדרים לפי מיטות ומעבר שנה בלחיצה.", sc_link("groups")),
                card("file", "תיק חניך באתר Smart Campus", "כל הפרטים על תיק החניך והלוח החכם.", sc_link("student-file"))))
    q = [("מי רואה את תיק החניך?",
          "כל איש צוות רואה את החניכים שבאחריותו, לפי ההרשאות שהמוסד קבע. כל צפייה וכל הורדה מתועדות. בראש התיק מופיעה הודעה שהוא מכיל מידע רגיש לפי חוק הגנת הפרטיות."),
         ("מאיפה מגיע המידע לתיק?",
          "מכל המודולים: נוכחות, מרכז למידה, חוגים, טפסים ושאלונים, אישורי יציאה, תוכנית אישית, שיבוץ לקבוצות ולחדרים."),
         ("האם המדד הוא אבחנה?", "לא. מדד שינויי ההתנהגות הוא כלי עזר שמסתמך על הנתונים במערכת, ואינו מחליף את שיקול הדעת של הצוות.")]
    body += faq(q)
    body += cta("רוצים לראות תיק חניך אמיתי בהדגמה?", "נראה את התיק ואת הלוח החכם על נתוני דמו.",
                SC_BTNS.replace("btn alt", "btn ghost"))
    return dict(slug="מערכת-ניהול-חניכים", lang="he", title="מערכת ניהול חניכים | Smart Campus",
                desc="מערכת ניהול חניכים: תיק חניך דיגיטלי, לוח חכם, מדד שינויי התנהגות, קבוצות וחדרים "
                     "ותיעוד מכל הצוות. Smart Campus מבית סוואוסופט.",
                body=body, ld=[bc_ld([("smartcampus", "Smart Campus"), ("מערכת-ניהול-חניכים", "מערכת ניהול חניכים")]), faq_ld(q)])


def mosdot():
    nodes = [(50, 50, "רשת / רשות", "18 מוסדות, 4,960 תלמידים", "hub"),
             (22, 15, "תיכון הגפן", "3 תוכניות", ""), (78, 15, "כפר הנוער", "5 תוכניות", ""),
             (20, 67, "חטיבת הביניים", "2 תוכניות", ""), (80, 67, "בית ספר אלון", "4 תוכניות", ""),
             (32, 89, "אולפנה", "3 תוכניות", ""), (68, 89, "פנימייה", "6 תוכניות", "")]
    lines = "".join('<line x1="50%%" y1="50%%" x2="%s%%" y2="%s%%"/>' % (x, y) for x, y, *_ in nodes[1:])
    ns = "".join('<div class="n %s" style="left:%s%%;top:%s%%">%s<small>%s</small></div>' % (c, x, y, t, s)
                 for x, y, t, s, c in nodes)
    visual = ('<div class="net" aria-hidden="true"><svg class="lines" stroke="#C9D3E0" stroke-width="1.5" stroke-dasharray="4 5">%s</svg>%s</div>'
              % (lines, ns))
    body = hero("Smart Campus לרשתות ולרשויות", "ניהול מוסדות חינוך ממקום אחד",
                "לרשתות חינוך, לרשויות מקומיות ולארגונים שמפעילים תוכניות בכמה מוסדות: כל המוסדות, התוכניות והתלמידים "
                "במערכת אחת, עם לוח בקרה לכל רמה.",
                SC_BTNS, visual, crumb=crumbs((path("smartcampus"), "Smart Campus"), (None, "ניהול מוסדות חינוך")))
    body += ('<section class="sec"><div class="wrap">%s<div class="grid g3">%s%s%s</div></div></section>'
             % (head_sec("שלוש רמות", "לוח בקרה בשלוש רמות",
                         "מנהל ברשות רואה את כל התוכניות; מנהל תוכנית רואה את התוכנית שלו; מדריך רואה את הקבוצה שלו."),
                card("building", "כל התוכניות", "כמה תוכניות, קבוצות, מוסדות ותלמידים, נוכחות לפי ימים ומפגשים שלא דווחו."),
                card("layers", "תוכנית אחת", "מערכת שעות, עובדים, תלמידים, קבוצות, דיווחים ונתונים של התוכנית."),
                card("users", "קבוצה אחת", "התלמידים, המפגשים והנוכחות של הקבוצה, והסטטוס של כל תלמיד בתוכנית.")))
    body += ('<section class="sec white"><div class="wrap split"><div>%s%s</div><div class="grid g2">%s%s</div></div></section>'
             % (head_sec("מהשטח לשכר", "דיווחים, שעות ותשלום"),
                ticks(["תזכורת בלחיצה למי שלא דיווח על מפגש", "מפגש שבוטל מקבל סיבה מתוך רשימה",
                       "הרכז מאשר דיווחים, והם עוברים לדוח שכר", "טבלת שעות עבודה בצבעים: מה חסר, מה ממתין לאישור ומה אושר",
                       "לכל מוסד: תלמידים, תוכניות ונוכחות", "כל משתמש רואה את מה שההרשאות שלו מאפשרות"]),
                card("file", "תיק תלמיד הוליסטי", "כל התוכניות שהתלמיד משתתף בהן, ונתונים שכל תוכנית מגדירה לעצמה."),
                card("chart", "תוכנית עבודה אישית", "תוכנית לכל תלמיד, משותפת למחנך, לצוות התוכנית ולרכז ברשות.")))
    q = [("למי מתאים הפתרון?",
          "לרשויות מקומיות, לרשתות חינוך ולארגונים שמפעילים תוכניות חינוכיות בכמה מוסדות, ולכל מי שצריך לראות את כל המוסדות במקום אחד."),
         ("האם כל ארגון רואה את הנתונים של כולם?", "לא. כל משתמש רואה את מה שההרשאות שלו מאפשרות."),
         ("איפה אפשר לקרוא עוד?", "באתר Smart Campus יש עמודים מלאים על ניהול מוסדות ועל תוכניות חינוכיות.")]
    body += faq(q)
    body += cta("מנהלים כמה מוסדות?", "נראה בהדגמה איך נראה לוח הבקרה ברמה של כל התוכניות.",
                btn(sc_link("institutions"), "ניהול מוסדות באתר Smart Campus", "sc", ext=True) +
                btn(sc_link("programs"), "תוכניות חינוכיות", "ghost", ext=True))
    return dict(slug="ניהול-מוסדות-חינוך", lang="he", title="ניהול מוסדות חינוך | Smart Campus",
                desc="ניהול מוסדות חינוך ותוכניות חינוכיות ממקום אחד, לרשתות, לרשויות ולארגונים: נוכחות, "
                     "דיווחים, שעות עבודה ולוחות בקרה. מבית סוואוסופט.",
                body=body, ld=[bc_ld([("smartcampus", "Smart Campus"), ("ניהול-מוסדות-חינוך", "ניהול מוסדות חינוך")]), faq_ld(q)])


def tzevatim():
    def mini(title, sub, rows):
        return '<div class="panel-ui"><div class="pu-top"><b>%s</b><small>%s</small></div>%s</div>' % (title, sub, rows)
    s1 = mini("מנהלת הכפר", "לוח בקרה",
              '<div class="kpis"><div class="kpi"><b class="num">281</b><span>במוסד</span></div>'
              '<div class="kpi"><b class="num">96%</b><span>חזרו בזמן</span></div>'
              '<div class="kpi"><b class="num">7</b><span>קריאות פתוחות</span></div></div>')
    s2 = mini("מדריך, קבוצת ארז", "הקבוצה שלי",
              person(0, "יונתן כהן", "", '<span class="pill ok">נוכח</span>') +
              person(3, "נועה בן דוד", "", '<span class="pill info">בחוץ</span>', "blue"))
    s3 = mini("אחזקה", "הקריאות שלי",
              '<div class="rowi"><span class="av" style="background:#DC4446">!</span><span class="nm">שקע חשמל שנשלף<small>בניין ארז, חדר 14</small></span>'
              '<span class="pill bad">בטיחות</span></div>'
              '<div class="rowi"><span class="av" style="background:#C98A0B">2</span><span class="nm">ברז דולף<small>מטבח</small></span>'
              '<span class="pill late">חשוב</span></div>')
    s1 = s1.replace('class="panel-ui"', 'class="panel-ui s1"', 1)
    s2 = s2.replace('class="panel-ui"', 'class="panel-ui s2"', 1)
    s3 = s3.replace('class="panel-ui"', 'class="panel-ui s3"', 1)
    visual = '<div class="stack" aria-hidden="true">%s%s%s</div>' % (s1, s2, s3)
    body = hero("Smart Campus לצוותים", "כלי עבודה לצוותים של כפרי נוער ופנימיות",
                "כל תפקיד בכפר נכנס למערכת ורואה את מה שרלוונטי לו. בלי טבלאות כפולות ובלי לחפש מי אחראי.",
                SC_BTNS, visual, crumb=crumbs((path("smartcampus"), "Smart Campus"), (None, "צוותים של כפרי נוער ופנימיות")))
    roles = [
        ("מנ", "מנהל או מנהלת הכפר", "את כל הכפר: נוכחות, יציאות, איחורים, אירועים חריגים וקריאות פתוחות.",
         "מקבלים החלטות לפי נתונים, ולא לפי מי שהספיק להתקשר."),
        ("רפ", "רכז או רכזת פנימייה", "את הבניינים והקבוצות, ואת החניכים שאין עליהם תיעוד כבר שבועות.",
         "שולחים בקשת ״צפי נשארי שבת״ ומשבצים חניכים לחדרים."),
        ("מד", "מדריך או מדריכה", "את הקבוצה שלהם, את תיק החניך ואת אישורי היציאה.",
         "מסמנים נוכחות, מתעדים שיחות ומוציאים אישורי יציאה."),
        ("אב", "אם בית", "את הבניין, החדרים והמיטות, ואת הקריאות שנפתחו בבניין.",
         "פותחים קריאת אחזקה עם תמונה ועוקבים אחריה עד שהיא נסגרת."),
        ("קב", "קב״ט ומאבטחים", "מי בפנים ומי בחוץ, אישורים בתוקף, מבקרים צפויים וחריגות.",
         "סורקים QR בשער, רושמים מבקרים ומטפלים במי שלא חזר בזמן. את התיק והתיעוד הם לא רואים."),
        ("אח", "אנשי אחזקה", "את הקריאות שלהם לפי דחיפות ולפי מקום.",
         "מעדכנים שהעבודה בוצעה, והמדווח מאשר שהתקלה תוקנה."),
        ("רל", "רכזת מרכז הלמידה", "את הלוח של כל המורים ואת רשימת ההמתנה.",
         "משבצים חניכים, מאשרים שעות למורים ומוציאים דוח לשכר."),
        ("הו", "הורים", "את הנוכחות, מערכת השעות ואישורי היציאה של הילד.",
         "שולחים בקשת יציאה מהנייד ומקבלים עדכון כשהיא מאושרת."),
    ]
    rc = "".join('<div class="role rv"><div class="who"><span class="av" style="background:%s">%s</span><h3>%s</h3></div>'
                 '<dl><dt>מה רואים</dt><dd>%s</dd><dt>מה עושים</dt><dd>%s</dd></dl></div>'
                 % (AVC[i % len(AVC)], a, h, see, do) for i, (a, h, see, do) in enumerate(roles))
    body += ('<section class="sec"><div class="wrap">%s<div class="grid g4">%s</div></div></section>'
             % (head_sec("לפי תפקיד", "מה רואה ומה עושה כל אחד"), rc))
    body += ('<section class="sec white"><div class="wrap split"><div>%s</div><div>%s</div></div></section>'
             % (head_sec("הרשאות", "כל אחד רואה רק את מה שמותר לו",
                         "ההרשאות נקבעות לפי תפקיד ולפי קבוצה. כך המאבטח רואה מי יצא, אבל לא את התיק; המדריך רואה את הקבוצה שלו; וההנהלה רואה הכל."),
                ticks(["הרשאות לפי תפקיד, לפי קבוצה ולפי מודול", "הרשאה זמנית למדריך תורן, למשל בשבת",
                       "כל צפייה וכל הורדה של מידע רגיש מתועדות", "תקני ISO 27001 ו-ISO 27799"])))
    q = [("כמה זמן לוקח לצוות ללמוד את המערכת?",
          "כל איש צוות רואה רק את המסכים של התפקיד שלו, ולכן הלמידה מהירה. ההטמעה וההדרכה נעשות בעברית."),
         ("מה קורה כשאיש צוות עוזב?", "חוסמים את המשתמש שלו, והחניכים שבאחריותו עוברים לאיש צוות אחר. המידע נשאר במוסד.")]
    body += faq(q)
    body += cta("רוצים לראות את המערכת מהעיניים של הצוות שלכם?", "בהדגמה נעבור על המסכים של כל תפקיד.",
                SC_BTNS.replace("btn alt", "btn ghost"))
    return dict(slug="צוותים-של-כפרי-נוער-ופנימיות", lang="he",
                title="ניהול צוותים בכפרי נוער ופנימיות | Smart Campus",
                desc="Smart Campus לצוותים של כפרי נוער ופנימיות: מה רואים ועושים המנהל, הרכז, המדריך, אם הבית, "
                     "המאבטח ואיש האחזקה. מבית סוואוסופט.",
                body=body, ld=[bc_ld([("smartcampus", "Smart Campus"), ("צוותים-של-כפרי-נוער-ופנימיות", "צוותים של כפרי נוער ופנימיות")]), faq_ld(q)])


def about():
    rows = [("נוסדה", "<span class=\"num\">2016</span>, ירושלים"),
            ("תחומי פעילות", "חינוך, אבטחה ובקרת כניסה, אחזקה, מוקדי שירות, אוטומציה של תהליכים"),
            ("הפתרון המוביל", "Smart Campus"),
            ("לקוחות", "מעל <span class=\"num\">250</span> מוסדות בישראל"),
            ("תקנים", "ISO 27001 ו-ISO 27799"),
            ("משרד החינוך", "ספק מאושר")]
    visual = ('<div class="panel-ui profile"><div class="pf-top"><img src="/emblem.png" width="56" height="51" alt="">'
              '<span><b>סוואוסופט</b><small>Sveosoft</small></span></div><dl>%s</dl></div>'
              % "".join("<div><dt>%s</dt><dd>%s</dd></div>" % r for r in rows))
    body = hero("", "אודות סוואוסופט",
                "חברת תוכנה ישראלית מירושלים, מאז 2016. עשר שנים של אפיון, פיתוח, הטמעה ותמיכה "
                "במערכות שמנהלות את העבודה של ארגונים.",
                btn(path("contacts-he"), "דברו איתנו") + '<a class="tl" href="/#expertise">תחומי הפעילות</a>',
                visual, crumb=crumbs((None, "אודות")), strip=False)
    body += ('<section class="sec"><div class="wrap split top"><div>%s</div><div class="prose">'
             '<p>סוואוסופט הוקמה בירושלים בשנת 2016, מתוך מטרה אחת: לבנות תוכנה שעושה סדר בעבודה של ארגונים. '
             'לאורך השנים פיתחנו מערכות למוקדי שירות, לניהול קשרי לקוחות, לניהול עבודות שטח ולאוטומציה של תהליכים עסקיים.</p>'
             '<p>מתוך הניסיון הזה נבנה Smart Campus, מערכת לניהול מוסדות חינוך ופנימיות. היא פותחה יחד עם מנהלים, '
             'מדריכים, רכזים, מאבטחים ואנשי אחזקה, ומשמשת היום מעל 250 מוסדות בישראל.</p>'
             '<p>הצוות שלנו משלב אפיון, פיתוח, הטמעה ותמיכה. אנחנו מלווים כל לקוח לאורך זמן, כי מערכת טובה נמדדת '
             'בשנים שבהן היא עובדת, ולא ביום שבו היא עולה לאוויר.</p></div></div></section>'
             % head_sec("", "מי אנחנו"))
    body += clients_block()
    values = [("אחריות לטווח ארוך", "אנחנו נשארים עם הלקוח אחרי ההטמעה: תמיכה, שיפורים ותשובות, שנה אחרי שנה."),
              ("פשוט למי שעובד בשטח", "מדריך במשמרת לילה או מאבטח בשער צריכים להבין את המסך בשנייה. לשם אנחנו מכוונים."),
              ("אבטחת מידע בלי פשרות", "הסמכות ISO 27001 ו-ISO 27799, הרשאות לפי תפקיד ותיעוד של כל גישה למידע רגיש."),
              ("תמיכה בעברית", "צוות שמכיר את הלקוחות ואת העבודה שלהם, ועונה בשפה שלהם."),
              ("שיפור מתמיד", "כל שיפור במערכת מגיע לכל הלקוחות, בלי גרסאות שנשארות מאחור."),
              ("שקיפות", "אומרים מה המערכת יודעת לעשות ומה עוד לא, ומתכננים יחד את הצעד הבא.")]
    body += ('<section class="sec mist"><div class="wrap">%s<ul class="fields">%s</ul></div></section>'
             % (head_sec("", "איך אנחנו עובדים עם לקוחות"),
                "".join("<li><h3>%s</h3><p>%s</p></li>" % v for v in values)))
    body += security_block()
    body += contact_block()
    return dict(slug="about-he", lang="he", title="אודות סוואוסופט | Sveosoft",
                desc="סוואוסופט (Sveosoft) היא חברת תוכנה ישראלית מירושלים, מאז 2016: מערכות לניהול תהליכים בארגונים, "
                     "ובהן Smart Campus, שמשמשת מעל 250 מוסדות.",
                body=body, ld=[bc_ld([("about-he", "אודות")])])


def contacts():
    body = hero("", "דברו איתנו",
                "שאלה, אתגר בארגון או התעניינות ב-Smart Campus: התקשרו או כתבו, ונחזור אליכם בהקדם.",
                ('<a class="btn pri" href="tel:%s">חייגו <span class="num">%s</span></a>' % (C["tel"], C["phone"])) +
                btn("mailto:" + C["email"], "שלחו מייל", "alt"),
                person_card(), crumb=crumbs((None, "צור קשר")), strip=False)
    steps = [("שיחה קצרה", "מספרים לנו על הארגון ועל מה שלא עובד היום."),
             ("פגישה או הדגמה", "מבינים את התהליך לעומק, ומראים איך פתרון יכול להיראות."),
             ("הצעה מסודרת", "מקבלים הצעה ברורה: מה נבנה, באיזה סדר ובאיזה לוח זמנים.")]
    body += ('<section class="sec"><div class="wrap split top"><div>%s</div><div class="next-steps"><ol>%s</ol></div></div></section>'
             % (head_sec("", "מה קורה אחרי שפונים", "בלי טפסים ארוכים ובלי מוקד. מדברים עם מי שמכיר את המערכות."),
                "".join('<li><span><b>%s</b><small>%s</small></span></li>' % s for s in steps)))
    links = [(DEMO, "תיאום הדגמה", "בוחרים מועד ביומן ומקבלים הדגמה של Smart Campus"),
             (SC + "/login/", "כניסה למערכת של המוסד", "מחפשים את המוסד ונכנסים למערכת שלו"),
             (SC + "/guides/", "מדריכים וסרטונים", "מדריך לכל מודול באתר Smart Campus"),
             (SC + "/modules/", "כל המודולים", "עמוד לכל מודול, עם הסבר מלא")]
    body += ('<section class="sec mist"><div class="wrap">%s<div class="topics">%s</div></div></section>'
             % (head_sec("", "כבר עובדים עם Smart Campus?"),
                "".join('<a class="topic" href="%s" rel="noopener"><b>%s</b><small>%s</small></a>' % l for l in links)))
    return dict(slug="contacts-he", lang="he", title="צור קשר | Sveosoft סוואוסופט",
                desc="צרו קשר עם סוואוסופט: טלפון %s, %s, %s, %s. שיחת היכרות, שאלות על Smart Campus ותיאום הדגמה."
                     % (C["phone"], C["email"], C["street_he"], C["city_he"]),
                body=body, ld=[bc_ld([("contacts-he", "צור קשר")])])


def accessibility():
    body = ('<section class="hero light"><div class="wrap" style="grid-template-columns:1fr"><div>%s'
            '<h1>הצהרת נגישות</h1><p class="sub">עדכון אחרון: דצמבר 2026</p></div></div></section>' % crumbs((None, "הצהרת נגישות")))
    body += ('<section class="sec"><div class="wrap"><div class="prose">'
             '<p>סוואוסופט רואה חשיבות במתן שירות שוויוני לכל המשתמשים, ובכלל זה אנשים עם מוגבלות. '
             'האתר נבנה מחדש בשנת 2026 לפי ההנחיות של תקן ישראלי 5568 ו-WCAG 2.1 ברמה AA.</p>'
             '<h2>מה עשינו באתר</h2><ul><li>מבנה כותרות ברור וקישור לדילוג לתוכן</li>'
             '<li>ניווט מלא במקלדת וסימון ברור של הפריט שבפוקוס</li><li>ניגודיות צבעים מספקת וטקסט שאפשר להגדיל</li>'
             '<li>טקסט חלופי לרכיבים גרפיים, והסתרה של רכיבים קישוטיים מקוראי מסך</li>'
             '<li>האנימציות נעצרות כשבמכשיר מוגדרת העדפה לצמצום תנועה</li></ul>'
             '<h2>נתקלתם בבעיה?</h2><p>אם משהו באתר לא נגיש לכם, נשמח לדעת ולתקן. כתבו ל '
             '<a href="mailto:%s">%s</a> או התקשרו ל <a class="num" href="tel:%s">%s</a>.</p>'
             '</div></div></section>' % (C["email"], C["email"], C["tel"], C["phone"]))
    return dict(slug="accessibility", lang="he", title="הצהרת נגישות | Sveosoft",
                desc="הצהרת הנגישות של אתר סוואוסופט (Sveosoft): מה עשינו כדי שהאתר יהיה נגיש, ואיך לפנות אלינו בנושא נגישות.",
                body=body)


def not_found():
    body = ('<section class="hero"><div class="wrap" style="grid-template-columns:1fr"><div>'
            '<div class="kick">404</div><h1>העמוד לא נמצא</h1><p class="sub">ייתכן שהכתובת השתנתה. '
            'אפשר להמשיך מכאן:</p><div class="acts">%s%s%s</div></div></div></section>'
            % (btn("/", "לדף הבית"), btn(path("smartcampus"), "Smart Campus", "ghost"),
               btn(path("contacts-he"), "צור קשר", "ghost")))
    return dict(slug="404", lang="he", title="העמוד לא נמצא | Sveosoft", desc="העמוד לא נמצא.", body=body)


def work():
    """/work: forms of Hanoar Hatsioni youth village, used daily by the farm's youth on their phones.
    A page of its own (no site menu), not in the sitemap. The photo is the farm itself, from the old page."""
    def tile(key, cls, ic, title, note, label, go=False):
        return ('<a class="wk-tile %s" href="%s" rel="noopener" aria-label="%s"><span class="ic">%s</span>'
                '<span class="tx"><b>%s</b><small>%s</small></span>%s</a>'
                % (cls, FORMS[key], label, icon(ic), title, note, '<span class="go">לטופס</span>' if go else ""))
    body = ('<div class="wk">'
            '<div class="wk-bg" aria-hidden="true"><img src="/farm/farm-800.jpg" '
            'srcset="/farm/farm-800.jpg 800w, /farm/farm-1500.jpg 1500w" sizes="100vw" alt="" width="800" height="598"></div>'
            '<main id="main" class="wk-main">'
            '<div class="wk-intro"><img class="wk-farm" src="/farm/farm-logo-white.png" width="340" height="52" '
            'alt="חוות הנוער הציוני ע״ש ד״ר ישראל גולדשטיין">'
            '<h1>דיווח שעות והרשמה לעבודה</h1><p>בוחרים טופס, ממלאים ושולחים.</p></div>'
            '<div class="wk-sheet">'
            '<h2 class="wk-h">דיווח שעות</h2>%s'
            '<h2 class="wk-h">הרשמה לעבודה</h2><div class="wk-pair">%s%s</div>'
            '<p class="wk-note">הטפסים נפתחים ב-Google Forms.</p>'
            '<footer class="wk-foot"><a class="wk-sv" href="/"><img src="/logo-mark.png" width="150" height="36" alt="Sveosoft"></a>'
            '<a href="%s">הצהרת נגישות</a></footer>'
            '</div></main></div>'
            % (tile("workhours", "hours", "clock", "דיווח שעות עבודה", "שם, מקום עבודה, תאריך ושעות",
                    "דיווח שעות עבודה", go=True),
               tile("preparation1", "guests", "people", "הכנה לאורחים", "שם, קבוצה וטלפון", "הרשמה להכנה לאורחים"),
               tile("preparation2", "pnim", "home", "הכנה לפנימייה", "שם, קבוצה וטלפון", "הרשמה להכנה לפנימייה"),
               path("accessibility")))
    return dict(slug="work", lang="he", title="דיווח שעות והרשמה לעבודה, חוות הנוער הציוני | Sveosoft",
                desc="דיווח שעות עבודה, הרשמה להכנה לאורחים והרשמה להכנה לפנימייה בחוות הנוער הציוני.",
                body=body, noindex=True, bare=True)


def pages():
    return [home(), smartcampus(), kfar_noar(), pnimia(), merkaz_lemida(), nochechut(), chanichim(),
            mosdot(), tzevatim(), about(), contacts(), accessibility(), work()]
