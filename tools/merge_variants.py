"""Merge topic variants (tips/checklist/cost/services/guide) into one page per topic."""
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
SUF = ["-near-me", "-nearme", "-repairs", "-repair", "-tips", "-checklist", "-cost",
       "-services", "-guide", "-home-repair", "-home-repairs", "-maintenance"]

def key(f):
    s = re.sub(r"^page\d+[-_]", "", f[:-5]).lower()
    ch = True
    while ch:
        ch = False
        for suf in SUF:
            if s.endswith(suf):
                s = s[:-len(suf)]
                ch = True
    return re.sub(r"[-_]+", "-", s).strip("-")

def words(f):
    h = open(f"{ROOT}/{f}", encoding="utf-8", errors="ignore").read()
    h = re.sub(r"(?s)<(script|style).*?</\1>", " ", h)
    return len(re.sub(r"<[^>]+>", " ", h).split())

def score(f):
    h = open(f"{ROOT}/{f}", encoding="utf-8", errors="ignore").read()
    s = 0
    if "<table" in h:
        s += 100
    if 'class="faq"' in h:
        s += 60
    if "-near-me" in f:
        s -= 20
    return s + words(f) / 100

groups = {}
for f in live:
    k = key(f)
    if k and k not in SKIP:
        groups.setdefault(k, []).append(f)

todo = [(k, sorted(fs, key=score, reverse=True)) for k, fs in groups.items() if len(fs) > 1]
print(f"groups: {len(todo)} pages: {sum(len(x[1]) for x in todo)}")
for k, fs in todo:
    print(f"  {k}: keep {fs[0]} | " + ", ".join(fs[1:]))

if not APPLY:
    raise SystemExit

rules = []
for k, fs in todo:
    for f in fs[1:]:
        rules.append((f"/{f}", f"/{fs[0]}"))
with open(f"{ROOT}/_redirects", "a", encoding="utf-8") as fh:
    fh.write("\n# merge-topic-variants\n")
    for a, b in rules:
        fh.write(f"{a} {b} 301\n")
print(f"added {len(rules)} redirects")