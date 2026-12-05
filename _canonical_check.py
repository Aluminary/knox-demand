import csv, json, os, re, urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r["path"] for r in rows if r["fallback"] != "True"]

def get(path):
    req = urllib.request.Request(BASE + "/" + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return path, r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return path, getattr(e, "code", "ERR"), ""

def one(path):
    _, _, html = get(path)
    def g(pat, flags=re.S | re.I):
        m = re.search(pat, html, flags)
        return m.group(1).strip() if m else ""
    return {
        "path": path,
        "canonical": g(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']'),
        "og_url": g(r'<meta[^>]+property=["\']og:url["\'][^>]*content=["\'](.*?)["\']'),
        "og_title": g(r'<meta[^>]+property=["\']og:title["\'][^>]*content=["\'](.*?)["\']'),
        "robots": g(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\'](.*?)["\']'),
        "h1_count": len(re.findall(r"<h1[ >]", html, re.I)),
    }

out = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(one, real)):
        out.append(r)
        if (i + 1) % 200 == 0:
            print("done", i + 1, flush=True)

json.dump(out, open("_audit_meta.json", "w"), indent=1)
print("\ntotal:", len(out))
print("missing canonical:", sum(1 for r in out if not r["canonical"]))
print("missing og:url:", sum(1 for r in out if not r["og_url"]))
print("multiple h1:", sum(1 for r in out if int(r["h1_count"]) != 1))
print("robots meta:", sum(1 for r in out if r["robots"]))

canon = [r["canonical"] for r in out if r["canonical"]]
print("unique canonicals:", len(set(canon)), "of", len(canon))
if canon:
    bad = [c for c in canon if "https://https://" in c or c.rstrip("/") == BASE + "/"]
    print("malformed/global canonical:", len(bad), bad[:5])
og = [r["og_url"] for r in out if r["og_url"]]
print("og:url malformed (https://https://):", sum(1 for c in og if "https://https://" in c))
print("sample og:url:", og[:3])