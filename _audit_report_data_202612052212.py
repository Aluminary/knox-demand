import csv, json, requests
from bs4 import BeautifulSoup
from collections import defaultdict

CSV = "_audit_5cd66aa1_20261205_final.csv"
rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
print("rows", len(rows))

by_title = defaultdict(list)
for r in rows:
    if r["title"]:
        by_title[r["title"]].append(r["path"])
dups = {t: ps for t, ps in by_title.items() if len(ps) > 1}
print("\nduplicate title groups:", len(dups), "pages involved:", sum(len(v) for v in dups.values()))
for t, ps in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:12]:
    print(f"\n[{len(ps)}] {t[:110]}")
    print("   ", ps[:8])

print("\n--- missing content pages live check ---")
BASE = "https://5cd66aa1.knox-demand.pages.dev"
home_sig = None
for p in ["/page08-electrical.html", "/page500-story-home-journey.html", "/page501-story-home-fixes-planting.html",
          "/about.html", "/browse.html", "/glossary.html", "/privacy.html", "/search.html", "/"]:
    r = requests.get(BASE + p, timeout=30)
    s = BeautifulSoup(r.text, "html.parser")
    t = s.title.get_text(strip=True) if s.title else ""
    h1 = s.find("h1").get_text(" ", strip=True) if s.find("h1") else ""
    print(f"{p:<58} {r.status_code} {len(r.content):>6} | {t[:80]} | H1: {h1[:50]}")