import re, json, os, requests
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

si = requests.get(BASE + "/search-index.json", headers=UA, timeout=60).json()["pages"]
paths = []
for p in si:
    slug = p["slug"]
    path = "/" if slug in ("index.html", "") else "/" + slug[:-5] if slug.endswith(".html") else "/" + slug
    if path not in paths:
        paths.append(path)
paths.append("/")

def scan(path):
    try:
        r = requests.get(BASE + path, headers=UA, timeout=30)
        h = r.text
    except Exception as e:
        return {"path": path, "err": str(e)[:60]}
    title = re.search(r"<title>(.*?)</title>", h, re.S)
    title = re.sub(r"\s+", " ", title.group(1)).strip() if title else ""
    # well-formed meta description
    meta = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', h, re.I)
    meta2 = re.search(r'<meta\s+content="([^"]*)"\s+name="description"', h, re.I)
    desc = (meta or meta2)
    # malformed: description text present but tag not well formed
    raw_desc = re.search(r'name="description"\s+content="([^"]*)"', h, re.I)
    malformed_desc = bool(raw_desc) and not desc
    canonical = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', h, re.I)
    if not canonical:
        canonical = re.search(r'<link[^>]+href="([^"]+)"[^>]+rel="canonical"', h, re.I)
    ogimage = bool(re.search(r'<meta[^>]+property="og:image"[^>]*content="([^"]+)"', h, re.I))
    ld = re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)
    ld_ok = ld_bad = 0
    hosts = set()
    for b in ld:
        try:
            json.loads(b)
            ld_ok += 1
        except Exception:
            ld_bad += 1
        for m in re.finditer(r'https://(?:https://)?([\w\-]+\.pages\.dev)', b):
            hosts.add(m.group(1))
    # internal links (relative, .html or root-relative)
    hrefs = re.findall(r'href="([^"]+)"', h, re.I)
    int_links = [x for x in hrefs if re.match(r'^(/?[a-zA-Z0-9_\-]+\.html|/page\d)', x) and not x.startswith("http")]
    int_links2 = [x for x in hrefs if x.startswith("/") and not x.startswith("http")]
    return {"path": path, "http": r.status_code, "len": len(h), "title": title,
            "has_desc": bool(desc), "malformed_desc": malformed_desc,
            "desc_len": len(desc.group(1)) if desc else 0,
            "canonical": (canonical.group(1) if canonical else ""),
            "og_image": ogimage, "ld_ok": ld_ok, "ld_bad": ld_bad, "hosts": sorted(hosts),
            "internal_links": len(int_links) + len(int_links2),
            "sample_link": (int_links + int_links2)[:1]}

results = {}
with ThreadPoolExecutor(max_workers=20) as ex:
    futs = {ex.submit(scan, p): p for p in paths}
    for f in as_completed(futs):
        results[futs[f]] = f.result()

rows = list(results.values())
print("PAGES", len(rows))
print("HTTP", {k: sum(1 for r in rows if r.get("http") == k) for k in {r.get("http") for r in rows}})
print("NO well-formed meta description:", sum(1 for r in rows if not r.get("has_desc")))
print("malformed (text present, tag broken):", sum(1 for r in rows if r.get("malformed_desc")))
print("has canonical:", sum(1 for r in rows if r.get("canonical")))
print("has og:image:", sum(1 for r in rows if r.get("og_image")))
print("JSON-LD valid blocks:", sum(r.get("ld_ok", 0) for r in rows), "invalid:", sum(r.get("ld_bad", 0) for r in rows))
print("pages with 0 valid JSON-LD:", sum(1 for r in rows if r.get("ld_ok", 0) == 0))
print("pages with 0 internal links:", sum(1 for r in rows if r.get("internal_links", 0) == 0))
print("internal links: total", sum(r.get("internal_links", 0) for r in rows))

print("\n--- hosts found in JSON-LD ---")
from collections import Counter
c = Counter()
for r in rows:
    for x in r.get("hosts", []):
        c[x] += 1
print(c.most_common(10))

print("\n--- sample: page22 / page01 / page30 ---")
for p in ["/page01-afford", "/page22", "/page30", "/"]:
    r = next((x for x in rows if x["path"] == p), None)
    if r:
        print(p, "| ld_ok", r.get("ld_ok"), "ld_bad", r.get("ld_bad"), "hosts", r.get("hosts"),
              "canon", r.get("canonical")[:80], "ogimg", r.get("og_image"), "intlinks", r.get("internal_links"),
              "desc", r.get("desc_len"), "malformed", r.get("malformed_desc"))

print("\n--- pages with no canonical ---")
nc = [r["path"] for r in rows if not r.get("canonical")]
print(len(nc), nc[:20])

print("\n--- pages with 0 internal links ---")
z = [r["path"] for r in rows if r.get("internal_links", 0) == 0]
print(len(z), z[:20])

print("\n--- malformed desc pages ---")
md = [r["path"] for r in rows if r.get("malformed_desc")]
print(len(md), md)