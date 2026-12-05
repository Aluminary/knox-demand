import json, re, urllib.request
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
data = json.load(open("_audit_live_final.json"))
real = [r for r in data if not r["fallback"] and r["path"] != "index.html"]
fb = [r for r in data if r["fallback"] and r["path"] != "index.html"]

print("live non-index real:", len(real), "missing fallback:", len(fb))

def pnum(p):
    m = re.match(r'page(\d+)', p)
    return int(m.group(1)) if m else 0
real_nums = sorted({pnum(r["path"]) for r in real})
print("real page-number range:", real_nums[0], "-", real_nums[-1], "distinct:", len(real_nums))
fb_nums = sorted({pnum(r["path"]) for r in fb})
print("fallback page-number range:", fb_nums[0] if fb_nums else None, "-", fb_nums[-1] if fb_nums else None, "distinct:", len(fb_nums))

blocks = Counter((pnum(r["path"]) // 50) * 50 for r in fb)
print("fallback by 50-block:", sorted(blocks.items()))
rblocks = Counter((pnum(r["path"]) // 50) * 50 for r in real)
print("real by 50-block:", sorted(rblocks.items()))

tc = Counter(r["title"] for r in real)
dups = [(t, c) for t, c in tc.items() if c > 1]
print("\nduplicate titles:", len(dups), "pages involved:", sum(c for _, c in dups))
for t, c in sorted(dups, key=lambda x: -x[1])[:10]:
    print(f"  x{c}: {t[:80]}")

zero = [r for r in real if r["meta_len"] == 0]
short = [r for r in real if 0 < r["meta_len"] < 100]
mid = [r for r in real if 100 <= r["meta_len"] < 140]
good = [r for r in real if 140 <= r["meta_len"] <= 160]
print("\nmeta buckets: zero", len(zero), "<100", len(short), "100-139", len(mid), "140-160", len(good))

print("title <50:", sum(1 for r in real if r["title_len"] < 50), " 50-60:", sum(1 for r in real if 50 <= r["title_len"] <= 60), " >60:", sum(1 for r in real if r["title_len"] > 60))

req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        si = json.loads(r.read())
    sp = si.get("pages", [])
    print("\nlive SI entries:", len(sp))
    slugs = set(p["slug"] for p in sp)
    live_slugs = set(r["path"] for r in data)
    print("SI not live (local):", len(slugs - live_slugs), sorted(slugs - live_slugs)[:10])
    print("live not in SI:", len(live_slugs - slugs), sorted(live_slugs - slugs)[:10])
except Exception as e:
    print("live SI error:", e)

def raw(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.headers.get("Content-Type"), r.read()
for p in ["/robots.txt", "/sitemap.xml"]:
    st, ct, b = raw(p)
    home = raw("/")[2]
    print(f"{p}: {st} {ct} len={len(b)} same_as_homepage={b == home} starts_doctype={b[:15]!r}")