#!/usr/bin/env python3
import json, os, re
import urllib.request, urllib.error
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev/"
OUT = r"C:\Users\Nathans first comput\knox\_audit_run5"
UA = {"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_t = False; self.t = []; self.desc = None; self.h1 = []; self._h = False
        self.ld = []; self._ld = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_t = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description": self.desc = a.get("content")
        elif tag == "h1": self._h = True
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json": self._ld = []
    def handle_endtag(self, tag):
        if tag == "title": self.in_t = False
        elif tag == "h1": self._h = False
        elif tag == "script" and self._ld is not None:
            self.ld.append("".join(self._ld)); self._ld = None
    def handle_data(self, d):
        if self.in_t: self.t.append(d)
        if self._h: self.h1.append(d)
        if self._ld is not None: self._ld.append(d)


def get(path):
    try:
        req = urllib.request.Request(BASE + path, headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.getcode(), r.read().decode("utf-8", "replace"), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, "", e.url
    except Exception as e:
        return None, "", str(e)


def parse(body):
    p = P(); p.feed(body)
    types = []
    for raw in p.ld:
        try:
            d = json.loads(raw)
            for x in (d if isinstance(d, list) else [d]):
                if isinstance(x, dict) and x.get("@type"):
                    types.append(x["@type"])
        except Exception:
            pass
    return re.sub(r"\s+", " ", "".join(p.t)).strip(), (p.desc or "").strip(), re.sub(r"\s+", " ", "".join(p.h1)).strip(), types


for path in ["about.html", "about", "privacy.html", "privacy", "glossary.html", "glossary",
             "browse.html", "browse", "search.html", "search", "sitemap.xml", "robots.txt",
             "no-such-page-xyz", "page08-electrical", "page500-story-home-journey"]:
    st, body, final = get(path)
    title, desc, h1, types = parse(body) if body else ("", "", "", [])
    print(f"{path:42} -> {st} final={final.split('/')[-1][:40]:42} bytes={len(body):6} title={title[:60]!r} h1={h1[:50]!r} schema={set(types)}")
