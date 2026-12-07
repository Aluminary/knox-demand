import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from collections import Counter

root = r"C:\Users\Nathans first comput\knox"
base = "https://5cd66aa1.knox-demand.pages.dev"
d = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
slugs = [p["slug"] for p in d["pages"]]

def fetch(slug):
    import urllib.request
    req = urllib.request.Request(f"{base}/{slug}", headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return slug, r.read().decode("utf-8", "ignore")
    except Exception:
        return slug, ""

def blocks(html):
    out = []
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        out.append(m.group(1).strip())
    return out

def check(slug, html):
    if not html:
        return dict(slug=slug, err="fetch")
    bl = blocks(html)
    types = []
    bad_json = []
    org_urls = []
    for b in bl:
        try:
            data = json.loads(b)
        except Exception as e:
            bad_json.append(str(e)[:60])
            continue
        if isinstance(data, dict):
            types.append(data.get("@type"))
            if data.get("@type") == "Organization":
                org_urls.append(data.get("url"))
            for k in ("mainEntity", "itemListElement", "item"):
                pass
        elif isinstance(data, list):
            for it in data:
                if isinstance(it, dict):
                    types.append(it.get("@type"))
                    if it.get("@type") == "Organization":
                        org_urls.append(it.get("url"))
    return dict(slug=slug, blocks=len(bl), types=tuple(types), bad_json=bad_json, org_urls=org_urls)

res = {}
with ThreadPoolExecutor(max_workers=24) as ex:
    for slug, html in ex.map(fetch, slugs):
        res[slug] = check(slug, html)

print("pages:", len(res))
print("total jsonld blocks:", sum(r["blocks"] for r in res.values()))
print("pages with 0 blocks:", sum(1 for r in res.values() if r["blocks"] == 0))
print("pages with bad json:", sum(1 for r in res.values() if r["bad_json"]))
print("\ntype distribution:")
c = Counter()
for r in res.values():
    for t in r["types"]:
        c[t] += 1
for t, n in c.most_common(15):
    print(f"  {t}: {n}")

print("\n-- org url issues --")
for r in res.values():
    for u in r["org_urls"]:
        if "https://https://" in u or u.count("knox-demand.pages.dev") > 1:
            print(r["slug"], "->", u)
            break

print("\n-- pages with no FAQPage/Article/Breadcrumb --")
for r in res.values():
    ts = set(r["types"])
    if not ({"FAQPage", "Article", "BreadcrumbList", "WebPage", "Service", "LocalBusiness"} & ts):
        print(r["slug"], r["types"][:4])
