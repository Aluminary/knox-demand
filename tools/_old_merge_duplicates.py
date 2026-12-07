"""Merge same-job pages: keep the longest, redirect the rest to it (301, files kept)."""
import os, re, sys, json

ROOT = "content"
APPLY = "--apply" in sys.argv

srcs = set()
for line in open(f"{ROOT}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))
live = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html") and f not in srcs]

SKIP = {"index", "browse", "search", "glossary", "about", "terms", "contact", "privacy"}

def stem(f):
    s = f[:-5]
    s = re.sub(r"^page\d+_", "", s)
    s = s.replace("-near-me", "").replace("-nearme", "")
    s = re.sub(r"-repairs?$", "", s)
    s = re.sub(r"[-_]+", "-", s)
    return s.lower()

def words(f):
    h = open(f"{ROOT}/{f}", encoding="utf-8", errors="ignore").read()
    h = re.sub(r"(?s)<(script|style).*?</\1>", " ", h)
    return len(re.sub(r"<[^>]+>", " ", h).split())

groups = {}
for f in live:
    if stem(f) in SKIP or stem(f) == "":
        continue
    groups.setdefault(stem(f), []).append(f)

todo = []
for k, fs in sorted(groups.items()):
    if len(fs) > 1:
        fs_sorted = sorted(fs, key=lambda f: ("-near-me" in f, -words(f)))
        todo.append((k, fs_sorted))

print(f"groups: {len(todo)} pages: {sum(len(x[1]) for x in todo)}")
for k, fs in todo:
    print(f"  {k}: {', '.join(fs)}")

if not APPLY:
    print("\n(dry run — pass --apply)")
    raise SystemExit

rules = []
for k, fs in todo:
    canon = fs[0]
    for f in fs[1:]:
        if f == canon:
            continue
        rules.append((f"/{f}", f"/{canon}"))

with open(f"{ROOT}/_redirects", "a", encoding="utf-8") as fh:
    fh.write("\n# merge-duplicates: same job, different URL -> canonical\n")
    for a, b in rules:
        fh.write(f"{a} {b} 301\n")

print(f"\nadded {len(rules)} redirects")