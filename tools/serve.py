#!/usr/bin/env python3
"""Local preview of the static sveosoft.com copy, served like GitHub Pages.

/<slug> -> site/<slug>.html, / -> site/index.html. Hebrew addresses work.
Usage: python3 tools/serve.py [port]   (default 8790; SITE_DIR=_snapshot for the old copy)
"""
import http.server
import os
import sys
import urllib.parse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", os.environ.get("SITE_DIR", "docs"))
PORT = int(os.environ.get("PORT") or (sys.argv[1] if len(sys.argv) > 1 else 8790))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def translate_path(self, path):
        clean = urllib.parse.unquote(urllib.parse.urlsplit(path).path)
        clean = clean.strip("/") or "index"
        full = os.path.normpath(os.path.join(ROOT, clean))
        if not full.startswith(os.path.normpath(ROOT)):
            return os.path.join(ROOT, "404.html")
        for cand in (full, full + ".html", os.path.join(full, "index.html")):
            if os.path.isfile(cand):
                return cand
        return os.path.join(ROOT, "404.html")

    def log_message(self, *a):
        pass


http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
