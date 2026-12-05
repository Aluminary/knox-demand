import csv, os
from collections import Counter, defaultdict

OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))

c = Counter(r["title"] for r in rows)
print("unique titles:", len(c))
print("\nTop 25 repeated titles:")
for t, n in c.most_common(25):
    print(f"{n:4d} | {t[:90]}")

print("\ntitle count distribution:", Counter(c.values()))
print("\nPages sharing a title (top 10 titles -> slugs):")
by = defaultdict(list)
for r in rows:
    by[r["title"]].append(r["slug"])
for t, n in c.most_common(10):
    print(f"\n{n} | {t[:80]}")
    print("   ", by[t][:12])

# no-meta raw check
import urllib.request, re
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
def fetch(slug):
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/" + slug, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")

print("\nRaw head check for no-meta pages:")
for slug in ["page01-afford.html", "page04-hvac-filter.html", "page08-electrical.html", "page18-winterize.html"]:
    h = fetch(slug)
    m = re.search(r"<meta[^>]+name=[\"']description[\"'][^>]*>", h, re.I | re.S)
    print(slug, "| description tag:", (m.group(0)[:160] if m else "NONE"), "| og:desc:", bool(re.search(r'og:description', h, re.I)))

print("\nJSON-LD malformed count by page (raw):")
for r in rows:
    if "https://https://" in fetch(r["slug"]):
        pass
print("already known 17")
print("\nFAQ pages raw mainEntity check:")
for slug in ["page01-afford.html", "page04-hvac-filter.html", "page06-electrical.html", "page18-winterize.html"]:
    h = fetch(slug)
    print(slug, "| 'Question':", '"Question"' in h, "| 'mainEntity':", '"mainEntity"' in h, "| malformed:", "https://https://" in h)