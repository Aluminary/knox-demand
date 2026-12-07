import csv, json, hashlib, re
from collections import Counter
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"
HDRS = {"User-Agent": UA}

rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
indexed = [r for r in rows if "not in search-index" not in (r["issues"] or "")]
extra = [r for r in rows if "not in search-index" in (r["issues"] or "")]

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def schema_info(html):
    soup = BeautifulSoup(html, "html.parser")
    blocks = soup.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()})
    valid = bad = 0
    types = []
    bad_host = False
    breadcrumb = 0
    empty_faq = 0
    no_img_article = 0
    no_date_article = 0
    for b in blocks:
        raw = (b.string or b.get_text() or "").strip()
        if not raw:
            bad += 1
            continue
        try:
            data = json.loads(raw)
        except Exception:
            bad += 1
            continue
        valid += 1
        nodes = data.get("@graph") if isinstance(data, dict) and isinstance(data.get("@graph"), list) else ([data] if isinstance(data, dict) else data)
        if isinstance(nodes, dict):
            nodes = [nodes]
        for n in nodes if isinstance(nodes, list) else []:
            if not isinstance(n, dict):
                continue
            t = n.get("@type")
            if t:
                types.append(t if isinstance(t, str) else ",".join(map(str, t)))
            s = json.dumps(n, ensure_ascii=False)
            if "https://https://" in s or "knox-demand.pages.dev.knox-demand.pages.dev" in s:
                bad_host = True
            if t == "BreadcrumbList":
                breadcrumb += 1
            if t == "FAQPage":
                me = n.get("mainEntity")
                if not isinstance(me, list) or not me:
                    empty_faq += 1
            if t == "Article":
                if not n.get("image"):
                    no_img_article += 1
                if not (n.get("datePublished") or n.get("dateModified")):
                    no_date_article += 1
    return {"valid": valid, "bad": bad, "types": list(dict.fromkeys(types)), "bad_host": bad_host,
            "breadcrumb": breadcrumb, "empty_faq": empty_faq,
            "no_img": no_img_article, "no_date": no_date_article}

def get(path):
    try:
        r = requests.get(BASE + path, timeout=30, headers=HDRS, allow_redirects=True)
        return r.status_code, r.headers.get("x-robots-tag", ""), r.text
    except Exception as e:
        return "ERR", "", str(e)

# re-fetch indexed pages for schema detail
print("Re-fetching", len(indexed), "indexed pages for schema detail...")
stats = Counter()
bad_host_pages = []
empty_faq_pages = []
no_breadcrumb = 0
for r in indexed:
    code, xrobots, html = get("/" + (r["path"].lstrip("/") if r["path"] != "/" else ""))
    si = schema_info(html)
    stats["pages"] += 1
    stats["valid_blocks"] += si["valid"]
    stats["bad_blocks"] += si["bad"]
    stats["bad_host"] += int(si["bad_host"])
    stats["empty_faq"] += si["empty_faq"]
    stats["no_breadcrumb"] += int(si["breadcrumb"] == 0)
    stats["no_img"] += si["no_img"]
    stats["no_date"] += si["no_date"]
    if si["bad_host"]:
        bad_host_pages.append(r["path"])
    if si["empty_faq"]:
        empty_faq_pages.append((r["path"], si["empty_faq"]))

print("\nSCHEMA DETAIL (indexed 692)")
for k, v in stats.items():
    print(f"  {k}: {v}")
print("  pages with malformed host:", len(bad_host_pages))
print("  pages with empty FAQPage:", len(empty_faq_pages))
print("  empty FAQ pages:", empty_faq_pages[:20])

# sample 470 missing pageNN files
import os
root_html = [f for f in os.listdir(".") if f.endswith(".html")]
page_files = [f for f in root_html if re.match(r"page\d+.*\.html$", f)]
si = json.load(open("search-index.json", encoding="utf-8-sig"))
si_slugs = set(p["slug"] for p in si["pages"])
missing = [f for f in page_files if f[:-5] not in set(s[:-5] for s in si_slugs)]
print("\nMISSING pageNN files:", len(missing))
sample = missing[:8]
for f in sample:
    path = "/" + f[:-5]
    code, xrobots, html = get(path)
    title = BeautifulSoup(html, "html.parser").title.get_text(strip=True) if BeautifulSoup(html, "html.parser").title else ""
    print(f"  {path:<55} http={code} title={title[:50]!r} bytes={len(html)} xrobots={xrobots!r}")

# robots/sitemap
print("\nROBOTS/SITEMAP")
for p in ["/robots.txt", "/sitemap.xml"]:
    code, xrobots, html = get(p)
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else ""
    print(f"  {p:<15} http={code} type={ 'text/html' if '<html' in html.lower() else 'other'} bytes={len(html)} title={title[:60]!r} xrobots={xrobots!r}")

# live vs local search index
live = requests.get(BASE + "/search-index.json", timeout=30, headers=HDRS).json()
live_slugs = [p["slug"] for p in live["pages"]]
local = json.load(open("search-index.json", encoding="utf-8-sig"))
local_slugs = [p["slug"] for p in local["pages"]]
print("\nSI live", len(live_slugs), "unique", len(set(live_slugs)))
print("SI local", len(local_slugs), "unique", len(set(local_slugs)))
print("live==local slugs:", set(live_slugs) == set(local_slugs))
print("live==local json hash:", hashlib.sha256(json.dumps(live, sort_keys=True).encode()).hexdigest()[:16],
      hashlib.sha256(json.dumps(local, sort_keys=True).encode()).hexdigest()[:16])