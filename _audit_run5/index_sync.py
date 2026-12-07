#!/usr/bin/env python3
import json, os, re
from html.parser import HTMLParser

ROOT = r"C:\Users\Nathans first comput\knox\content"


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_t = False; self.t = []; self.desc = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_t = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description": self.desc = a.get("content")
    def handle_endtag(self, tag):
        if tag == "title": self.in_t = False
    def handle_data(self, d):
        if self.in_t: self.t.append(d)


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


idx = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))["pages"]
title_mis, desc_mis, missing = [], [], []
for p in idx:
    f = os.path.join(ROOT, p["slug"])
    if not os.path.exists(f):
        missing.append(p["slug"]); continue
    pg = P(); pg.feed(open(f, encoding="utf-8", errors="replace").read())
    t = norm(" ".join(pg.t)); d = norm(pg.desc)
    if t and t != p["title"]:
        title_mis.append((p["slug"], p["title"][:60], t[:60]))
    if d and p.get("description") and d != p["description"]:
        desc_mis.append((p["slug"], len(d), len(p["description"])))

print("index pages:", len(idx), "missing files:", missing)
print("title mismatches:", len(title_mis))
for s, a, b in title_mis[:15]:
    print(f"  {s:45} INDEX: {a}\n  {'':45} HTML : {b}")
print("desc mismatches:", len(desc_mis))
for s, a, b in desc_mis[:10]:
    print(f"  {s:45} index_desc_len={a} html_desc_len={b}")
