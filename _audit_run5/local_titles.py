#!/usr/bin/env python3
import os, re, collections
from html.parser import HTMLParser

ROOT = r"C:\Users\Nathans first comput\knox\content"


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_t = False; self.t = []
    def handle_starttag(self, tag, attrs):
        if tag == "title": self.in_t = True
    def handle_endtag(self, tag):
        if tag == "title": self.in_t = False
    def handle_data(self, d):
        if self.in_t: self.t.append(d)


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()

titles = {}
for f in sorted(os.listdir(ROOT)):
    if f.endswith(".html"):
        p = P(); p.feed(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read())
        titles[f] = norm(" ".join(p.t))

print("local html:", len(titles))
print("with '30 Minutes':", sum(1 for t in titles.values() if "30 Minutes" in t))
print("with '(No Pro Needed)' or '(No Plumber Needed)':", sum(1 for t in titles.values() if "No Pro Needed" in t or "No Plumber Needed" in t))
c = collections.Counter(titles.values())
print("duplicate title groups:", len([1 for v in c.values() if v > 1]), "pages in dup groups:", sum(v for v in c.values() if v > 1))
print("unique titles:", len(c))
print("sample 30-Minute titles:")
for f, t in list(titles.items()):
    if "30 Minutes" in t:
        print("  ", f, "->", t[:100])
