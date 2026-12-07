#!/usr/bin/env python3
import os, re, urllib.request, urllib.error
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev/"
UA = {"User-Agent": "Mozilla/5.0"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_t = False; self.t = []; self.h1 = []; self._h = False
    def handle_starttag(self, tag, attrs):
        if tag == "title": self.in_t = True
        elif tag == "h1": self._h = True
    def handle_endtag(self, tag):
        if tag == "title": self.in_t = False
        elif tag == "h1": self._h = False
    def handle_data(self, d):
        if self.in_t: self.t.append(d)
        if self._h: self.h1.append(d)


def get(path):
    try:
        req = urllib.request.Request(BASE + path, headers=UA)
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.getcode(), r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, str(e)


files = ["about.html", "browse.html", "dummy_check.html", "glossary.html", "live_home.html",
         "live_p01.html", "live_p03.html", "live_p19.html", "live_page01.html",
         "page08-electrical.html", "page500-story-home-journey.html",
         "page501-story-home-fixes-planting.html", "privacy.html", "search.html"]
for f in files:
    st, body = get(f)
    p = P(); p.feed(body)
    title = re.sub(r"\s+", " ", " ".join(p.t)).strip()
    h1 = re.sub(r"\s+", " ", " ".join(p.h1)).strip()
    print(f"{f:45} {st} bytes={len(body):6} title={title[:60]!r} h1={h1[:50]!r}")
