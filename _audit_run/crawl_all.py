#!/usr/bin/env python3
"""Full live SEO audit of Knox Demand. Crawls every page, checks HTTP/title/meta/H1/JSON-LD."""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from html import unescape

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = "content"
OUT_CSV = "_audit_run/audit_5cd66aa1_2026-12-05.csv"
OUT_JSON = "_audit_run/audit_5cd66aa1_2026-12-05.json"
UA = "Mozilla/5.0 (compatible; SEOAudit/1.0)"

def get(path, timeout=25):
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        return e.code, body, dict(e.headers or {})
    except Exception as e:
        return "ERR", str(e), {}

def clean(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = unescape(s)
    return re.sub(r"\s+", " ", s).strip()

def analyze(path, html, status):
    rec = {"slug": path.lstrip("/"), "status": status, "bytes": len(html)}
    # title
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    rec["title"] = clean(m.group(1)) if m else ""
    # meta description - handle content before/after name
    m = re.search(
        r"<meta[^>]+name=[\"']description[\"'][^>]*content=[\"'](.*?)[\"']",
        html, re.S | re.I)
    if not m:
        m = re.search(
            r"<meta[^>]+content=[\"'](.*?)[\"'][^>]*name=[\"']description[\"']",
            html, re.S | re.I)
    rec["meta"] = unescape(m.group(1)).strip() if m else ""
    # h1s
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    rec["h1_count"] = len(h1s)
    rec["h1"] = clean(h1s[0]) if h1s else ""
    # json-ld
    blocks = re.findall(r"<script[^>]+type=[\"']application/ld\+json[\"'][^>]*>(.*?)</script>",
                        html, re.S | re.I)
    types, ld_ok, ld_bad = [], 0, []
    for b in blocks:
        b = b.strip()
        if not b:
            continue
        try:
            obj = json.loads(b)
            ld_ok += 1
            if isinstance(obj, dict):
                t = obj.get("@type")
                if isinstance(t, list):
                    types.extend(t)
                elif t:
                    types.append(t)
            elif isinstance(obj, list):
                for o in obj:
                    if isinstance(o, dict) and o.get("@type"):
                        types.append(o["@type"])
        except Exception:
            ld_bad.append(b[:120])
    rec["ld_blocks"] = len(blocks)
    rec["ld_valid"] = ld_ok
    rec["ld_bad"] = len(ld_bad)
    rec["ld_types"] = ",".join(dict.fromkeys(types))
    # canonical / robots / og
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html, re.I)
    rec["canonical"] = unescape(m.group(1)).strip() if m else ""
    m = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\'](.*?)["\']', html, re.I)
    rec["robots"] = m.group(1).strip() if m else ""
    return rec

def main():
    # page list: all repo html files (705) — these are the site's real page files
    files = sorted(f for f in os.listdir(ROOT) if f.endswith(".html"))
    # ensure index.html included at root
    pages = []
    seen = set()
    for f in files:
        if f not in seen:
            seen.add(f)
            pages.append("/" + f)
    if "/index.html" not in seen:
        pages.append("/index.html")

    print(f"pages to crawl: {len(pages)}", flush=True)

    results = []
    start = time.time()
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(get, p): p for p in pages}
        for i, fut in enumerate(as_completed(futs), 1):
            p = futs[fut]
            try:
                status, html, hdr = fut.result()
                rec = analyze(p, html, status)
            except Exception as e:
                rec = {"slug": p.lstrip("/"), "status": "ERR", "title": "", "meta": "",
                       "h1": "", "h1_count": 0, "ld_blocks": 0, "ld_valid": 0,
                       "ld_bad": 0, "ld_types": "", "canonical": "", "robots": "", "bytes": 0}
                rec["error"] = str(e)
            results.append(rec)
            if i % 50 == 0:
                print(f"  {i}/{len(pages)} ({time.time()-start:.0f}s)", flush=True)

    # dedupe by slug (index.html vs /)
    by_slug = {}
    for r in results:
        by_slug[r["slug"]] = r
    results = [by_slug[k] for k in sorted(by_slug)]

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)

    cols = ["slug", "status", "title", "h1", "meta", "ld_types", "ld_blocks", "ld_valid",
            "ld_bad", "h1_count", "canonical", "robots", "bytes"]
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        f.write(",".join(cols) + "\n")
        import csv as _csv
        w = _csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in sorted(results, key=lambda x: x["slug"]):
            w.writerow(r)
    print("wrote", OUT_CSV, len(results))
    st = {}
    for r in results:
        st[r["status"]] = st.get(r["status"], 0) + 1
    print("status counts:", st)
    print("missing title:", sum(1 for r in results if not r.get("title")))
    print("missing meta:", sum(1 for r in results if not r.get("meta")))
    print("missing h1:", sum(1 for r in results if not r.get("h1")))
    print("no ld:", sum(1 for r in results if r.get("ld_blocks", 0) == 0))
    print("ld invalid blocks:", sum(1 for r in results if r.get("ld_bad", 0) > 0))
    print("multi h1:", sum(1 for r in results if r.get("h1_count", 0) > 1))

if __name__ == "__main__":
    main()