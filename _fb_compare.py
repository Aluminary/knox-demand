import re, os, html as ht
from collections import defaultdict

def text(path):
    h = open(path, encoding="utf-8", errors="ignore").read()
    h = re.sub(r"<script.*?</script>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", ht.unescape(h)).strip()

real_files = [f for f in os.listdir(".") if f.endswith(".html") and (f.startswith("page") or f in ("index.html", "about.html", "glossary.html"))]
# real deployed set from CSV
import csv
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = {r["path"] for r in rows if r["fallback"] != "True"}
fb = {r["path"] for r in rows if r["fallback"] == "True"}

real_hashes = defaultdict(list)
for f in real:
    if os.path.exists(f):
        real_hashes[text(f)].append(f)

match = 0
nomatch = []
for f in sorted(fb):
    if not os.path.exists(f):
        continue
    t = text(f)
    if t in real_hashes:
        match += 1
    else:
        nomatch.append(f)

print("fallback files with local content:", sum(1 for f in fb if os.path.exists(f)))
print("fallback pages whose local text matches a deployed page:", match)
print("fallback pages with no exact local text match:", len(nomatch))
print("examples no match:", nomatch[:10])

# page08 vs page06
for a, b in [("page08-electrical.html", "page06-electrical.html")]:
    if os.path.exists(a) and os.path.exists(b):
        ta, tb = text(a), text(b)
        print(f"\n{a}: {len(ta)} chars, {len(ta.split())} words")
        print(f"{b}: {len(tb)} chars, {len(tb.split())} words")
        print("exact text match:", ta == tb)
        print("similarity:", round(__import__("difflib").SequenceMatcher(None, ta[:3000], tb[:3000]).ratio(), 3))