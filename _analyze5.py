import csv, json, re, urllib.request, collections
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0"}

def get(p, timeout=25):
    try:
        r = urllib.request.urlopen(urllib.request.Request(BASE + "/" + p, headers=UA), timeout=timeout)
        return r.read().decode("utf-8", "replace")
    except Exception:
        return ""

rows = list(csv.DictReader(open("_audit_run2/audit.csv", encoding="utf-8")))
slugs = [r["slug"] for r in rows]

def check(slug):
    h = get(slug)
    valid = bool(re.search(r'<meta\s+name="description"', h, re.I))
    malformed = bool(re.search(r'name="description"\s+content=', h, re.I)) and not valid
    fields = collections.Counter()
    for b in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I):
        try: j = json.loads(b)
        except: continue
        if not isinstance(j, dict): continue
        if j.get("@type") == "Article":
            for k in ["headline", "description", "author", "publisher", "datePublished", "image", "url"]:
                if j.get(k): fields[k] += 1
    robots_noindex = bool(re.search(r'name="robots"[^>]*noindex', h, re.I))
    return slug, valid, malformed, dict(fields), robots_noindex, len(h)

res = {}
with ThreadPoolExecutor(max_workers=20) as ex:
    futs = {ex.submit(check, s): s for s in slugs}
    for i, f in enumerate(as_completed(futs)):
        try: res[f.result()[0]] = f.result()
        except Exception: pass
print("fetched:", len(res), "of", len(slugs))

valid = sum(1 for v in res.values() if v[1])
malformed = sum(1 for v in res.values() if v[2])
print("valid meta:", valid, "malformed:", malformed, "absent:", len(res) - valid - malformed)
print("malformed slugs:", [s for s, v in res.items() if v[2]])

agg = collections.Counter()
for s, v in res.items():
    for k, c in v[3].items(): agg[k] += c
print("Article field page counts:", dict(agg))
print("articles without datePublished:", sum(1 for s, v in res.items() if v[3].get("datePublished", 0) == 0 and v[3].get("headline", 0) > 0))
print("noindex pages:", sum(1 for v in res.values() if v[4]))

si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
print("\nSI entries:", len(si))
print("SI empty description:", sum(1 for p in si if not (p.get("description") or "").strip()))
print("SI empty title:", sum(1 for p in si if not (p.get("title") or "").strip()))

for p in ["sitemap.xml", "robots.txt"]:
    h = get(p)
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    print(f"/{p}: {len(h)} bytes, title={t.group(1).strip() if t else None}, xml={h.lstrip().startswith('<?xml')}")