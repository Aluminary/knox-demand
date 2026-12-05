import csv, json, re, urllib.request
from collections import Counter

OUT = "C:/Users/Nathans first comput/knox/_audit_run2"
rows = list(csv.DictReader(open(OUT + "/audit.csv", encoding="utf-8")))
BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0"}

def get(p):
    r = urllib.request.urlopen(urllib.request.Request(BASE + "/" + p, headers=UA), timeout=30)
    return r.read().decode("utf-8", "replace")

# canonical values
cans = Counter(r["canonical"][:80] for r in rows)
print("canonical sample:", cans.most_common(5))
print("canonical empty:", sum(1 for r in rows if not r["canonical"]))
print("canonical old deploy:", sum(1 for r in rows if "49ac77ed" in r["canonical"]))

# JSON-LD field completeness on a good page
h = get("page23_hvac-furnace-repair.html")
blocks = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I)
print("\npage23 ld blocks:", len(blocks))
for b in blocks[:1]:
    j = json.loads(b)
    print(json.dumps(j, indent=1)[:1800])

# OG tags
print("\nOG present:", sum(1 for r in rows if f'og:{r["slug"]}' or True))
og = 0
for r in rows[:200]:
    hh = get(r["slug"])
    if 'property="og:title"' in hh or "property='og:title'" in hh: og += 1
print("og:title in first 200 pages:", og)

# SI vs live titles/descriptions
si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
live = {r["slug"]: r for r in rows}
mism_t = [p["slug"] for p in si if p["slug"] in live and p["title"] != live[p["slug"]]["title"]]
print("\nSI title != live title:", len(mism_t), mism_t[:8])
mism_d = [p["slug"] for p in si if p["slug"] in live and (p.get("description") or "") != (live[p["slug"]]["meta"] or "")]
print("SI desc != live meta:", len(mism_d), mism_d[:8])
print("SI slugs with no live page:", [p["slug"] for p in si if p["slug"] not in live])

# 15 no-meta pages: inspect head
print("\n--- sample head page01 ---")
h = get("page01-afford.html")
print(h[:1500])