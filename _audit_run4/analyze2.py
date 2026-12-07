import csv, json, os, re
from collections import Counter

rows = list(csv.DictReader(open("_audit_run4/audit.csv", encoding="utf-8")))
print("ld_types top:", Counter(r["ld_types"] for r in rows).most_common(10))
print()
print("canonical values:", Counter(r["canonical"] for r in rows).most_common(5))
print()
# duplicate titles
titles = {}
for r in rows:
    titles.setdefault(r["title"], []).append(r["page"])
dups = {t: p for t, p in titles.items() if len(p) > 1}
print("duplicate titles:", len(dups))
for t, p in list(dups.items())[:10]:
    print("  ", t[:80], "->", p)
print()
# h1 duplicate with title?
same = sum(1 for r in rows if r["h1"] and r["title"] and r["h1"].lower() in r["title"].lower())
print("h1 contained in title:", same)
print()
# meta length overall
lens = [int(r["meta_len"]) for r in rows]
print("meta len min/median/max:", min(lens), sorted(lens)[len(lens)//2], max(lens))
print("meta 150-160:", sum(1 for x in lens if 150 <= x <= 160))
print("meta 120-149:", sum(1 for x in lens if 120 <= x < 150))
print("meta <120:", sum(1 for x in lens if x < 120))
print()
print("no-meta pages:", [r["page"] for r in rows if r["meta_len"] == "0"])
print()
# local files for the 8
print("=== local files ===")
for f in ["about.html", "browse.html", "glossary.html", "page08-electrical.html",
          "page500-story-home-journey.html", "page501-story-home-fixes-planting.html",
          "privacy.html", "search.html"]:
    p = os.path.join("content", f)
    if os.path.exists(p):
        raw = open(p, encoding="utf-8", errors="replace").read()
        m = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
        md = re.search(r'<meta name="description" content="(.*?)"', raw, re.S | re.I)
        print(f'{f:<45} bytes={len(raw):<7} title={(m.group(1).strip() if m else "NONE")[:70]!r} meta={len(md.group(1)) if md else 0}')
    else:
        print(f, "MISSING locally")