#!/usr/bin/env python3
"""Local content audit: compare with live findings."""
import collections, json, os, re
from html.parser import HTMLParser

ROOT = r"C:\Users\Nathans first comput\knox"
CONTENT = os.path.join(ROOT, "content")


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


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


def parse(path):
    p = P(); p.feed(open(path, encoding="utf-8", errors="replace").read())
    types = []
    for raw in p.ld:
        try:
            d = json.loads(raw)
            for x in (d if isinstance(d, list) else [d]):
                if isinstance(x, dict) and x.get("@type"):
                    types.append(x["@type"])
        except Exception:
            pass
    return dict(title=norm(" ".join(p.t)), desc=(p.desc or "").strip(), h1=norm(" ".join(p.h1)),
                types=types, breadcrumb="BreadcrumbList" in open(path, encoding="utf-8", errors="replace").read())


files = sorted(f for f in os.listdir(CONTENT) if f.endswith(".html"))
parsed = {f: parse(os.path.join(CONTENT, f)) for f in files}
print("local html files:", len(files))
print("no meta:", [f for f, v in parsed.items() if not v["desc"]])
print("no h1:", [f for f, v in parsed.items() if not v["h1"]])
print("no schema:", [f for f, v in parsed.items() if not v["types"]])
print("no breadcrumb:", len([f for f, v in parsed.items() if not v["breadcrumb"]]))
print("schema combos:", collections.Counter(";".join(v["types"]) for v in parsed.values()).most_common(10))
titles = collections.defaultdict(list)
for f, v in parsed.items():
    if v["title"]:
        titles[v["title"]].append(f)
dups = {t: s for t, s in titles.items() if len(s) > 1}
print("duplicate titles:", len(dups), "pages involved:", sum(len(s) for s in dups.values()))
for t, s in list(dups.items())[:8]:
    print("  ", t[:70], "->", len(s), s[:4])

# search index
idx = json.load(open(os.path.join(CONTENT, "search-index.json"), encoding="utf-8"))
print("\nsearch index pages:", len(idx["pages"]))
it = collections.defaultdict(list)
for p in idx["pages"]:
    it[p["title"]].append(p["slug"])
print("index duplicate titles:", len([t for t, s in it.items() if len(s) > 1]))
print("index slugs not in local html:", [p["slug"] for p in idx["pages"] if p["slug"] not in parsed])
print("local html not in index:", [f for f in files if f not in {p["slug"] for p in idx["pages"]}])
