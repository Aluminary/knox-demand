import csv, os, hashlib, urllib.request, urllib.error
from collections import Counter

OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
print("rows:", len(rows))

def rl(s):
    return len(s or "")

tl = [rl(r["title"]) for r in rows]
ml = [r["meta_len"] for r in rows if r["meta_len"] != ""]
ml = [int(x) for x in ml]
print("title len: min", min(tl), "max", max(tl), "mean", round(sum(tl)/len(tl), 1))
print(" title buckets:", {"<40": sum(1 for x in tl if x < 40), "40-49": sum(1 for x in tl if 40 <= x < 50),
                         "50-60": sum(1 for x in tl if 50 <= x <= 60), ">60": sum(1 for x in tl if x > 60)})
print("meta len: n", len(ml), "min", min(ml), "max", max(ml), "mean", round(sum(ml)/len(ml), 1))
print(" meta buckets:", {"<100": sum(1 for x in ml if x < 100), "100-119": sum(1 for x in ml if 100 <= x < 120),
                       "120-149": sum(1 for x in ml if 120 <= x < 150), "150-160": sum(1 for x in ml if 150 <= x <= 160),
                       ">160": sum(1 for x in ml if x > 160)})
print("h1 exactly 1:", sum(1 for r in rows if r["h1_count"] == "1"), "/", len(rows))
print("status 200:", sum(1 for r in rows if r["status"] == "200"), "/", len(rows))
print("unique titles:", len({r["title"] for r in rows}), "unique h1:", len({r["h1"] for r in rows}))
print("fallback-title pages:", [r["slug"] for r in rows if r["title"].startswith("Knox Demand | Every Homeowner")])
print("empty h1:", [r["slug"] for r in rows if not r["h1"]][:10])

# fetch a sample and compare body hash to fallback
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
def body(path):
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev" + path, headers={"User-Agent": UA})
    try:
        return urllib.request.urlopen(req, timeout=20).read()
    except Exception as e:
        return b""

fb = body("/nonexistent-xyz-123.html")
print("fallback len/hash:", len(fb), hashlib.md5(fb).hexdigest()[:8])
matches = []
for r in rows[:692]:
    b = body("/" + r["slug"])
    if hashlib.md5(b).hexdigest() == hashlib.md5(fb).hexdigest():
        matches.append(r["slug"])
print("pages identical to fallback:", len(matches), matches[:10])

# check the 14 local orphans live: which are real (non-fallback)
orphans = [".audit_scratch/home.html", ".audit_scratch/page01.html", "about.html", "dummy_check.html",
           "glossary.html", "live_home.html", "live_p01.html", "live_p03.html", "live_p19.html",
           "live_page01.html", "page08-electrical.html",
           "page500-story-home-journey.html.html", "page501-story-home-fixes-planting.html.html", "search.html"]
print("\norphan live check:")
for o in orphans:
    b = body("/" + o)
    real = hashlib.md5(b).hexdigest() != hashlib.md5(fb).hexdigest()
    print(f"  {o}: len={len(b)} fallback={not real} title_ok={b'<title>' in b}")