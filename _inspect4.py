import os, json, re

base = r"C:\Users\Nathans first comput\knox"
content = os.path.join(base, "content")
si = json.load(open(os.path.join(base, "_live_si.json"), encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}

files = sorted(f for f in os.listdir(content) if f.lower().endswith(".html"))
print("content html:", len(files))
real = [f for f in files if not (f.startswith("_") or f.startswith("live_") or f in ("dummy_check.html",))]
print("real content:", len(real))
print("not in index:", sorted(set(real) - si_slugs))
print("index not content:", sorted(si_slugs - set(real))[:20])
print("total index-not-content:", len(si_slugs - set(real)))

# check titles in index for duplicates
from collections import Counter
titles = Counter(p["title"] for p in si)
dups = {t: c for t, c in titles.items() if c > 1}
print("duplicate index titles:", len(dups))
for t, c in list(dups.items())[:10]:
    print("  ", c, t[:90])

# check index descriptions lengths
short = [p for p in si if len(p.get("description", "")) < 50]
print("short index descriptions:", len(short))
for p in short[:5]:
    print("  ", p["slug"], len(p.get("description", "")))