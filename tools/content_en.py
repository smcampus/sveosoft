"""English page of sveosoft.com (/en): the company in one page. Same blocks as the Hebrew home page."""
from build import CONTACT, SC, SITE
from content_he import LOGOS, emblem, certs

C = CONTACT

LOGOS_EN = ["Hadassah Neurim", "Ben Shemen", "Yemin Orde", "Kadoorie", "Kanot", "Ayanot", "Kfar Silver",
            "Mevo’ot Yam", "WIZO Hadassim", "Mikveh Israel", "Ramat Hadassah", "IASA", "MALI", "Nitzana",
            "Zionist Youth Farm", "Kiryat Ye’arim", "Atid Raziel", "Yoana Jabotinsky", "WIZO Nahalat Yehuda",
            "Manof", "Mevo’ot Iron", "Shomriya", "Ein Carmit", "AMIT", "Bnei Akiva Yeshiva Mateh Binyamin",
            "Branco Weiss Institute", "Gai", "Kedma"]


def btn(href, text, kind="pri", ext=False):
    return '<a class="btn %s" href="%s"%s>%s</a>' % (kind, href, ' rel="noopener"' if ext else "", text)


def head_sec(h2, lead=""):
    return '<div class="sec-head"><h2 class="h2">%s</h2>%s</div>' % (h2, '<p class="lead">%s</p>' % lead if lead else "")


def ticks(items):
    return '<ul class="ticks">%s</ul>' % "".join("<li>%s</li>" % i for i in items)


EXPERTISE = [
    ("Schools and boarding facilities",
     "Attendance, student files, exit permits, learning centres, clubs and parent updates. Smart Campus runs in more than 250 institutions.",
     (SC + "/en/", "About Smart Campus")),
    ("Security and access control",
     "Gate stations, personal QR codes that change every 15 seconds, gate and controller integration, and a dashboard for the security officer.",
     None),
    ("Maintenance and service requests",
     "A request opened from a phone with a photo, routed to the right person and closed only when the reporter confirms the fix.", None),
    ("Teams, shifts and working hours",
     "Hour reports, approvals and payroll-ready summaries by role, by site and by programme.", None),
    ("Contact centres and CRM",
     "Systems for service centres and customer management: cloud telephony, caller history on screen, messages and follow-up.", None),
    ("Business process automation",
     "Forms, approvals, reminders and reports that run on their own, instead of spreadsheets, paperwork and group chats.", None),
    ("Apps for field teams",
     "Tasks, locations, reports and photos from the field, on a phone, for people who don’t sit at a desk.", None),
    ("Dashboards for networks and authorities",
     "One view of many institutions and programmes, with permissions for every level and ready-made reports.", None),
]

PROCESS = [
    ("Learn the field", "We sit with the people who do the work and find where the day gets lost."),
    ("Design the solution", "We define what the system does, for whom and in what order, with nothing extra."),
    ("Build and test", "We build on a platform already running in hundreds of institutions and test it against real cases."),
    ("Roll out and train", "Training for every role, until the team works with the system on its own."),
    ("Support and improve", "Ongoing support and regular improvements that reach every customer."),
]

QUOTES = [
    ("The system doesn’t start and end with the child’s counselor. The system sees the child.",
     "Eli Nabutovsky", "Head of the boarding school", "Kfar Silver Youth Village", "eli"),
    ("I feel so much calmer. Finally, I get to focus on the child himself.",
     "Eden Arbiv", "11th-grade counselor, Naale program", "Ayanot Youth Village", "eden"),
    ("It brought us a lot of order and made us better educators.",
     "May Pinto", "Education coordinator", "Kfar Silver Youth Village", "may"),
]


def day_panel():
    tl = [("07:10", "Morning attendance", "12 groups reported", '<span class="pill ok">281 of 284</span>'),
          ("13:40", "Learning centre", "46 lessons today, 3 on the waiting list", ""),
          ("16:05", "Home leave", "18 students left with a permit", '<span class="pill info">Checked at the gate</span>'),
          ("19:30", "Maintenance request", "Air conditioner, room 14, Erez building", '<span class="pill late">Important</span>'),
          ("22:00", "Night attendance", "Every student is in", '<span class="pill ok">Done</span>')]
    items = "".join('<div class="ti"><div class="tt num">%s</div><div class="td"></div><div class="tc"><b>%s</b><span>%s</span>%s</div></div>'
                    % (t, b, s, ("<div>%s</div>" % p) if p else "") for t, b, s, p in tl)
    return ('<div class="panel-ui" aria-hidden="true"><div class="pu-top"><b>Today in the village</b><small>Monday, 12 Oct 2026</small></div>'
            '<div class="tl-day">%s</div></div>' % items)


def en_home():
    body = ('<section class="hero home"><div class="wrap"><div>'
            '<h1>Software that brings order to complex organisations</h1>'
            '<p class="sub">Sveosoft is a software company based in Jerusalem. Since 2016 we have designed, built and run '
            'systems that manage the daily work of organisations: schools and boarding facilities, security and access control, '
            'maintenance, contact centres and field teams.</p>'
            '<div class="acts"><a class="btn light" href="#contact">Arrange a call</a>'
            '<a class="tl" href="tel:%s">or call %s</a></div></div>'
            '<div class="vis">%s</div></div>'
            '<div class="wrap reg"><dl class="register">'
            '<div><dt>Founded</dt><dd>2016, Jerusalem</dd></div>'
            '<div><dt>Customers</dt><dd>250+ institutions</dd></div>'
            '<div><dt>Information security</dt><dd>ISO 27001, ISO 27799</dd></div>'
            '<div><dt>Ministry of Education</dt><dd>Approved supplier</dd></div>'
            '</dl></div></section>' % (C["tel"], C["phone_intl"], emblem()))
    logos = "".join('<li><img src="/clients/%s" alt="%s" loading="lazy"></li>' % (f, n)
                    for (f, _), n in zip(LOGOS, LOGOS_EN))
    body += ('<section class="clients"><div class="wrap">%s<ul class="logos">%s</ul></div></section>'
             % (head_sec("Organisations that work with us",
                         "Youth villages, boarding schools, yeshivas, education networks and nonprofits: some of the 250+ "
                         "institutions that use our systems every day."), logos))
    fields = "".join("<li><h3>%s</h3><p>%s</p>%s</li>"
                     % (h, p, '<a class="tl" href="%s" rel="noopener">%s</a>' % l if l else "") for h, p, l in EXPERTISE)
    body += ('<section class="sec" id="expertise"><div class="wrap">%s<ul class="fields">%s</ul>'
             '<p class="aside">Your field isn’t listed? <a class="tl" href="#contact">Tell us what isn’t working today</a>, '
             'and we’ll come back with a direction.</p></div></section>'
             % (head_sec("What we work on",
                         "Over ten years we have built systems for many fields. The same questions come up in every "
                         "organisation: who does what, when, and who needs to know. So every new project builds on what we "
                         "learned in the last one."), fields))
    body += ('<section class="sec sc-band" id="products"><div class="wrap split"><div><h2 class="h2">Smart Campus</h2>'
             '<p class="what">Management system for boarding schools, youth villages and schools. Our leading product.</p>'
             '<p style="margin-top:20px">Attendance, student files, exit permits, gate control, learning centres and maintenance '
             'in one system. Management sees the whole campus, staff work from their phones, and parents stay informed.</p>'
             '<p>More than 250 institutions work with Smart Campus today: youth villages and boarding schools, yeshivas, '
             'pre-military academies, schools and local authorities.</p>'
             '<div class="acts">%s<a class="tl" href="%s/meet/" rel="noopener">Book a demo</a></div></div>'
             '<div class="vis">%s</div></div></section>'
             % (btn(SC + "/en/", "Visit Smart Campus", "sc", ext=True), SC, day_panel()))
    steps = "".join('<li><span class="n num">%d</span><h3>%s</h3><p>%s</p></li>' % (i, h, p)
                    for i, (h, p) in enumerate(PROCESS, start=1))
    body += ('<section class="sec mist" id="process"><div class="wrap">%s<ol class="process">%s</ol></div></section>'
             % (head_sec("How a project works",
                         "Before writing a line of code, we learn how the work is done today and where it gets stuck. "
                         "That is how we build a system the team actually uses."), steps))
    q = "".join('<figure class="quote"><blockquote>“%s”</blockquote><figcaption>'
                '<img src="/people/%s.jpg" width="64" height="64" alt="" loading="lazy">'
                '<span><b>%s</b><small>%s<br>%s</small></span></figcaption></figure>' % (t, img, n, r, o)
                for t, n, r, o, img in QUOTES)
    body += ('<section class="sec"><div class="wrap">%s<div class="quotes">%s</div>'
             '<p class="more-link"><a class="tl" href="%s/en/" rel="noopener">Customer videos on the Smart Campus website</a></p>'
             '</div></section>'
             % (head_sec("What our customers say",
                         "Managers, counselors and coordinators who use our systems every day. The quotes come from customer "
                         "videos published on the Smart Campus website."), q, SC))
    body += ('<section class="sec dark" id="about"><div class="wrap split"><div>%s%s</div>%s</div></section>'
             % (head_sec("An Israeli software company, certified to international standards",
                         "Sveosoft was founded in Jerusalem in 2016. Over the years we have built systems for contact centres, "
                         "customer management, field work and process automation, and from that experience came Smart Campus. "
                         "Our systems hold sensitive data about children, staff and families, so security is part of the product. "
                         "The certificates were issued to Sveosoft; open either one."),
                ticks(["ISO 27001 and ISO 27799 certified", "Servers in the AWS Israel region",
                       "Permissions by role, group and module", "A log of every view and download of sensitive data",
                       "Approved supplier of the Israeli Ministry of Education"]),
                certs("en")))
    body += ('<section class="sec mist" id="contact"><div class="wrap contact"><div>'
             '<h2 class="h2">Talk to us</h2>'
             '<p class="lead">Tell us about your organisation and what isn’t working today. A short call is enough to see '
             'whether and how we can help.</p>'
             '<div class="acts"><a class="btn pri" href="tel:%s">Call %s</a><a class="tl" href="mailto:%s">or email us</a></div></div>'
             '<div class="person"><div class="who"><img src="/people/oleg.jpg" width="80" height="80" alt="Oleg" loading="lazy">'
             '<span><b>Oleg</b><span>CEO, Smart Campus</span></span></div><dl>'
             '<div><dt>Phone</dt><dd><a href="tel:%s">%s</a></dd></div>'
             '<div><dt>Email</dt><dd><a href="mailto:%s">%s</a></dd></div>'
             '<div><dt>Address</dt><dd>%s, %s, Israel</dd></div></dl></div></div></section>'
             % (C["tel"], C["phone_intl"], C["email"], C["tel"], C["phone_intl"], C["email"], C["email"],
                C["street_en"], C["city_en"]))
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "Sveosoft",
           "alternateName": ["סוואוסופט", "SVEOSOFT"], "url": SITE + "/", "logo": SITE + "/logo.png",
           "foundingDate": "2016", "email": C["email"], "telephone": C["phone_intl"],
           "address": {"@type": "PostalAddress", "streetAddress": C["street_en"], "addressLocality": C["city_en"],
                       "addressCountry": "IL"},
           "brand": {"@type": "Brand", "name": "Smart Campus", "url": SC + "/"}}]
    return dict(slug="en", lang="en", alt=[("he", "index"), ("en", "en")],
                title="Sveosoft | Software and business process automation",
                desc="Sveosoft builds and runs software for organisations since 2016: schools, security and access control, "
                     "maintenance, contact centres and process automation.",
                body=body, ld=ld)


def pages():
    return [en_home()]
