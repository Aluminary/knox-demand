#!/usr/bin/env python3
import json, os, re, urllib.request
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev/"
ROOT = r"C:\Users\Nathans first comput\knox\content"
UA = {"User-Agent": "Mozilla/5.0"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_t = False; self.t = []; self.desc = None; self.h1 = []; self._h = False
        self.ld = []; self._ld = None; self.skip = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "noscript"): self.skip += 1
        if tag == "title": self.in_t = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description": self.desc = a.get("content")
        elif tag == "h1": self._h = True
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json": self._ld = []
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"): self.skip -= 1
        if tag == "title": self.in_t = False
        elif tag == "h1": self._h = False
        elif tag == "script" and self._ld is not None:
            self.ld.append("".join(self._ld)); self._ld = None
    def handle_data(self, d):
        if self.skip: return
        if self.in_t: self.t.append(d)
        if self._h: self.h1.append(d)
        if self._ld is not None: self._ld.append(d)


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
    text = re.sub(r"\s+", " ", " ".join(p.t)).strip()
    return dict(title=" ".join(p.t).strip(), desc=p.desc or "", h1=" ".join(p.h1).strip(),
                types=types, textlen=len(re.sub(r"\s+", " ", body)[:200000]))


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


for slug in ["page01-afford", "page100_fabric-fabric-repair-services", "page04-hvac-filter"]:
    live = get(BASE + slug)
    loc = open(os.path.join(ROOT, slug + ".html"), encoding="utf-8", errors="replace").read()
    a, b = parse(live), parse(loc)
    print("=" * 20, slug)
    print(" LIVE  title:", a["title"][:90])
    print(" LOCAL title:", b["title"][:90])
    print(" LIVE  desc :", a["desc"][:100])
    print(" LOCAL desc :", b["desc"][:100])
    print(" LIVE  types:", a["types"], " LOCAL types:", b["types"])
    print(" LIVE h1:", a["h1"][:80])
    print(" LOCAL h1:", b["h1"][:80])
    print(" live bytes", len(live), "local bytes", len(loc))
