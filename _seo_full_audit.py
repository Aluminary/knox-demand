#!/usr/bin/env python3
import urllib.request, urllib.error, re, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
OUT = "_audit_run4.json"

d = json.load(open("search-index.json", encoding="utf-8"))
pages = d["pages"]
print("index pages:", len(pages), flush=True)

def fetch(slug, timeout=20):
    path = "/" + slug[:-5] if slug.lower().endswith(".html") else "/" + slug
    url = BASE + path
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEOBot/1.0)"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read().decode("utf-8", "replace")
            return {
                "slug": slug, "path": path, "status": r.status, "final": r.geturl(),
                "ctype": r.headers.get("Content-Type"), "robots": r.headers.get("x-robots-tag"),
                "body": body, "ms": int((time.time() - t0) * 1000),
            }
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "replace")
        except Exception:
            body = ""
        return {"slug": slug, "path": path, "status": e.code, "final": url, "ctype": e.headers.get("Content-Type"),
                "robots": e.headers.get("x-robots-tag"), "body": body, "ms": int((time.time() - t0) * 1000)}
    except Exception as e:
        return {"slug": slug, "path": path, "status": 0, "final": url, "ctype": None, "robots": None,
                "body": "", "error": str(e)[:120], "ms": int((time.time() - t0) * 1000)}

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def analyze(b):
    res = {"title": None, "desc": None, "h1": [], "h1_count": 0, "ld_blocks": 0, "ld_types": [], "ld_bad": 0,
           "canonical": None, "og_title": None, "og_desc": None, "meta_robots": None}
    t = re.search(r"<title[^>]*>(.*?)</title>", b, re.S | re.I)
    res["title"] = clean(t.group(1)) if t else None
    m = re.search(r'<meta\s+name=["\']description["\'][^>]*?content=["\'](.*?)["\']', b, re.S | re.I)
    if not m:
        m = re.search(r'<meta\s+content=["\'](.*?)["\'][^>]*?name=["\']description["\']', b, re.S | re.I)
    res["desc"] = clean(m.group(1)) if m else None
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", b, re.S | re.I)
    res["h1_count"] = len(h1s)
    res["h1"] = [clean(re.sub(r"<[^>]+>", " ", x)) for x in h1s]
    c = re.search(r'<link[^>]*rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', b, re.S | re.I)
    res["canonical"] = c.group(1).strip() if c else None
    o = re.search(r'<meta[^>]*property=["\']og:title["\'][^>]*content=["\'](.*?)["\']', b, re.S | re.I)
    res["og_title"] = clean(o.group(1)) if o else None
    o = re.search(r'<meta[^>]*property=["\']og:description["\'][^>]*content=["\'](.*?)["\']', b, re.S | re.I)
    res["og_desc"] = clean(o.group(1)) if o else None
    mr = re.search(r'<meta[^>]*name=["\']robots["\'][^>]*content=["\'](.*?)["\']', b, re.S | re.I)
    res["meta_robots"] = clean(mr.group(1)) if mr else None
    for s in re.findall(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', b, re.S | re.I):
        res["ld_blocks"] += 1
        try:
            v = json.loads(s.strip())
            arr = v if isinstance(v, list) else [v]
            for x in arr:
                if isinstance(x, dict):
                    res["ld_types"].append(x.get("@type"))
                else:
                    res["ld_bad"] += 1
        except Exception:
            res["ld_bad"] += 1
    return res

results = []
with ThreadPoolExecutor(max_workers=12) as ex:
    futs = {ex.submit(fetch, p["slug"]): p for p in pages}
    for i, f in enumerate(as_completed(futs), 1):
        p = futs[f]
        try:
            r = f.result()
        except Exception as e:
            r = {"slug": p["slug"], "status": 0, "error": str(e)[:120], "body": ""}
        a = analyze(r.get("body", ""))
        r.update(a)
        r["index_title"] = p.get("title")
        r["index_desc"] = p.get("description")
        results.append(r)
        if i % 100 == 0:
            print("done", i, flush=True)

results.sort(key=lambda x: x["slug"])
json.dump(results, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(results))
