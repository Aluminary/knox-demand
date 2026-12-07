"""Merge pages with identical H1: keep longest, redirect the rest (301, files kept)."""
import os, re, sys

ROOT = "content"
APPLY = "--apply" in sys.argv
srcs = set()
for line in open(f"{ROOT}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))
live = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html") and f not in srcs]
SKIP = {"index", "browse", "search", "glossary", "about", "terms", "contact", "privacy"}

def h1(f):
    h = open(f"{ROOT}/{f}", encoding="utf-8", errors="ignore").read()
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    if not m:
        return ""
    t = re.sub(r"<[^>]+>", "", m.group(1))
    return re.sub(r"\s+", " ", t).strip().lower()

def words(f):
    h = open(f"{ROOT}/{f}", encoding="utf-8", errors="ignore").read()
    h = re.sub(r"(?s)<(script|style).*?</\1>", " ", h)
    return len(re.sub(r"<[^>]+>", " ", h).split())

groups = {}
for f in live:
    if h1(f) and h1(f) not in SKIP:
        groups.setdefault(h1(f), []).append(f)

todo = [(k, sorted(fs, key=lambda f: (words(f), "-near-me" in f), reverse=True)) for k, fs in groups.items() if len(fs) > 1]
print(f"identical-H1 groups: {len(todo)} pages: {sum(len(x[1]) for x in todo)}")
for k, fs in todo:
    print("  ", k[:70], "->", fs[0], "|", ", ".join(fs[1:]))

if not APPLY:
    raise SystemExit

rules = []
for k, fs in todo:
    for f in fs[1:]:
        rules.append((f"/{f}", f"/{fs[0]}"))
with open(f"{ROOT}/_redirects", "a", encoding="utf-8") as fh:
    fh.write("\n# merge-identical-h1\n")
    for a, b in rules:
        fh.write(f"{a} {b} 301\n")
print(f"added {len(rules)} redirects")