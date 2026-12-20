#!/usr/bin/env python3
"""Make a static copy of the sveosoft.com Wix pages.

Usage: python3 -I tools/snapshot.py <source_html_dir> <out_dir> [page ...]

For each saved Wix page it removes the Wix scripts and widgets, keeps the
server-rendered markup and styles (so text, headings, titles and layout stay
as they were), downloads every image, font and stylesheet into
<out_dir>/_a/ and rewrites the links to them. Page addresses stay the same:
<slug>.html is served by GitHub Pages at /<slug>.
"""
import hashlib
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

SITE = "https://www.sveosoft.com"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131 Safari/537.36")
ASSET_HOSTS = ("static.wixstatic.com", "static.parastorage.com",
               "video.wixstatic.com", "siteassets.parastorage.com")
URL_RE = re.compile(r'https?://(?:%s)/(?:[^\s"\'()<>\\]|\([^\s"\'()<>\\]*\))+' %
                    "|".join(re.escape(h) for h in ASSET_HOSTS))

src_dir, out_dir = sys.argv[1], sys.argv[2]
only = set(sys.argv[3:])
asset_dir = os.path.join(out_dir, "_a")
os.makedirs(asset_dir, exist_ok=True)
with open(os.path.join(asset_dir, "facebook-white.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            '<path fill="#fff" d="M13.5 22v-8.2h2.8l.4-3.2h-3.2V8.5c0-.9.3-1.6'
            ' 1.6-1.6h1.7V4.1c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.4H7.3'
            'v3.2h2.8V22h3.4z"/></svg>')
cache = {}
failed = []


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read(), r.headers.get("Content-Type", "")
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(1 + attempt)
    raise err


def ext_for(url, ctype):
    path = urllib.parse.urlparse(url).path
    base = path.rsplit("/", 1)[-1]
    m = re.search(r"\.([A-Za-z0-9]{2,5})$", base)
    if m:
        return m.group(1).lower()
    for k, v in (("css", "css"), ("woff2", "woff2"), ("woff", "woff"),
                 ("png", "png"), ("jpeg", "jpg"), ("webp", "webp"),
                 ("svg", "svg"), ("gif", "gif"), ("mp4", "mp4")):
        if k in ctype:
            return v
    return "bin"


def localize(url):
    """Download an asset once; return its site-root path."""
    url = url.replace("&amp;", "&").rstrip(",")
    if url in cache:
        return cache[url]
    try:
        data, ctype = fetch(url)
    except Exception as e:  # noqa: BLE001
        failed.append((url, str(e)))
        cache[url] = url
        return url
    ext = ext_for(url, ctype)
    name = hashlib.sha1(url.encode()).hexdigest()[:16] + "." + ext
    if ext == "css":
        text = data.decode("utf-8", "replace")
        text = re.sub(r"/\*#\s*sourceMappingURL=[^*]*\*/", "", text)

        def css_url(m):
            ref = m.group(2)
            if ref.startswith("data:"):
                return m.group(0)
            absu = urllib.parse.urljoin(url, ref)
            if urllib.parse.urlparse(absu).hostname in ASSET_HOSTS:
                return "url(%s%s%s)" % (m.group(1), localize(absu), m.group(1))
            return m.group(0)
        text = re.sub(r"@font-face\s*\{[^}]*\}", one_font_format, text)
        text = re.sub(r'url\((["\']?)([^)"\']+)\1\)', css_url, text)
        data = text.encode("utf-8")
    with open(os.path.join(asset_dir, name), "wb") as f:
        f.write(data)
    cache[url] = "/_a/" + name
    return cache[url]


def clean(html):
    # Scripts, JSON blobs and script preloads.
    html = re.sub(r"<script\b.*?</script>", "", html, flags=re.S | re.I)
    html = re.sub(r'<link\b[^>]*rel="(?:preload|modulepreload|prefetch|'
                  r'preconnect|dns-prefetch)"[^>]*>', "", html, flags=re.I)
    html = re.sub(r'<meta\b[^>]*(?:name="generator"|http-equiv="X-Wix)[^>]*>',
                  "", html, flags=re.I)
    # Wix widgets that only work with Wix scripts (language menu, back to
    # top, chat, Facebook like button).
    html = re.sub(r"<iframe\b[^>]*>.*?</iframe>", "", html, flags=re.S | re.I)
    # Images: blurred placeholders (Wix sharpens them with a script) become
    # sharp images; ask for normal JPEG/PNG instead of AVIF.
    html = re.sub(r"/v1/fill/[^/\"']*blur_\d[^/\"']*/",
                  "/v1/fit/w_1920,h_1920,q_82,enc_auto/", html)
    html = html.replace("enc_avif", "enc_auto")
    # Wix stock Facebook icon is not downloadable: use our own white icon.
    html = re.sub(r'<img\b[^>]*da00086a27cc2c52ec7a11ec468c4d29\.wix_mp[^>]*>',
                  '<img src="/_a/facebook-white.svg" width="18" height="18" '
                  'alt="Facebook" style="width:18px;height:18px">', html)
    # Show elements that wait for a Wix entrance animation.
    html = re.sub(r'(<[a-zA-Z][\w-]*\b[^>]*\bid="comp-[^"]*")',
                  r'\1 data-motion-enter="done"', html)
    # Internal links become site-root links (the canonical stays absolute).
    def href(m):
        u = m.group(2)
        rest = u[len(SITE):] if u.startswith(SITE) else u[len(SITE) - 4:]
        return '%shref="%s"' % (m.group(1), rest or "/")
    html = re.sub(r'(<a\b[^>]*?)href="(https?://(?:www\.)?sveosoft\.com[^"]*)"',
                  href, html)
    html = re.sub(r"/\*#\s*sourceMappingURL=[^*]*\*/", "", html)
    # Fonts: keep one format per @font-face (woff2 when there is one).
    html = re.sub(r"@font-face\s*\{[^}]*\}", one_font_format, html)
    # Assets: download in parallel, then rewrite.
    urls = sorted(set(u.rstrip(",") for u in URL_RE.findall(html)))
    with ThreadPoolExecutor(16) as pool:
        list(pool.map(localize, urls))
    html = URL_RE.sub(lambda m: localize(m.group(0)) +
                      ("," if m.group(0).endswith(",") else ""), html)
    return html


def one_font_format(m):
    block = m.group(0)
    urls = re.findall(r'url\((["\']?)([^)"\']+)\1\)', block)
    urls = [u for _, u in urls]
    if not urls:
        return block
    pick = next((u for u in urls if ".woff2" in u), None) or \
        next((u for u in urls if ".woff" in u), None) or urls[0]
    fmt = "woff2" if ".woff2" in pick else ("woff" if ".woff" in pick else "truetype")
    body = re.sub(r"src\s*:[^;}]*;?", "", block[block.index("{") + 1:-1])
    body = body.strip().rstrip(";")
    return '@font-face{%s;src:url("%s") format("%s");font-display:swap}' % (
        body, pick, fmt)


EXTRA_HEAD = """<style>
/* static copy: no Wix scripts */
[data-motion-enter]{opacity:1!important;transform:none!important;animation:none!important}
</style>
"""

pages = sorted(f for f in os.listdir(src_dir) if f.endswith(".html"))
for fn in pages:
    slug = fn[:-5]
    if only and slug not in only:
        continue
    with open(os.path.join(src_dir, fn), encoding="utf-8") as f:
        html = f.read()
    html = clean(html)
    html = html.replace("</head>", EXTRA_HEAD + "</head>", 1)
    with open(os.path.join(out_dir, fn), "w", encoding="utf-8") as f:
        f.write(html)
    print("%-45s %7d KB" % (slug, len(html.encode()) // 1024))

print("assets:", len(cache), "failed:", len(failed))
for u, e in failed[:20]:
    print("  FAILED", u[:120], e[:80])
