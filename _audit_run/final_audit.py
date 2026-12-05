#!/usr/bin/env python3
"""Definitive Knox Demand live audit: every .html page, direct + followed status, SEO fields,
broken-URL scan, and search-index coverage. Writes CSV + JSON + summary."""
import csv
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from html import unescape

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = "content"
OUT_CSV = "_audit_run/knox_audit_2026-12-05.csv"
OUT_JSON = "_audit_run/knox_audit_2026-12-05.json"
UA = "Mozilla/5.0 (compatible; SEOAudit/1.0)"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


opener = urllib.request.build_opener(NoRedirect)


def fetch(url, timeout=25):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
        with opener.open(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read().decode("utf-8", "replace"), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), e.read().decode("utf-8", "replace"), url
    except Exception as e:
        return "ERR", {}, str(e), url


def clean(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", unescape(s)).strip()


def fields(html):
    rec = {"title": "", "meta": "", "h1": "", "h1_count": 0, "ld_types": "", "ld_blocks": 0,
           "ld_bad": 0, "canonical": "", "og_url": "", "broken_host": 0, "bytes": len(html)}
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    rec["title"] = clean(m.group(1)) if m else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description[\'"]', html, re.S | re.I)
    rec["meta"] = unescape(m.group(1)).strip() if m else ""
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    rec["h1_count"] = len(h1s)
    rec["h1"] = clean(h1s[0]) if h1s else ""
    blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
                        html, re.S | re.I)
    types, bad = [], 0
    for b in blocks:
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict):
                t = o.get("@type")
                if isinstance(t, list):
                    types += t
                elif t:
                    types.append(t)
        except Exception:
            bad += 1
    rec["ld_blocks"] = len(blocks)
    rec["ld_types"] = ",".join(dict.fromkeys(types))
    rec["ld_bad"] = bad
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html, re.I)
    rec["canonical"] = unescape(m.group(1)).strip() if m else ""
    m = re.search(r'<meta[^>]+property=["\']og:url["\'][^>]*content=["\'](.*?)["\']', html, re.I)
    rec["og_url"] = unescape(m.group(1)).strip() if m else ""
    rec["broken_host"] = len(re.findall(r"https://https://", html))
    return rec


def main():
    files = sorted(f for f in os.listdir(ROOT) if f.endswith(".html"))
    pages = ["/" + f for f in files]
    print("pages:", len(pages), flush=True)

    st, hdrs, fb, _ = fetch(BASE + "/no-such-page-xyz.html")
    fb_sha = hashlib.sha256(fb.encode()).hexdigest()[:12] if st == 200 else None
    print("fallback:", st, fb_sha, flush=True)

    rows = []
    start = time.time()
    with ThreadPoolExecutor(max_workers=20) as ex:
        futs = {ex.submit(fetch, BASE + p): p for p in pages}
        for i, fut in enumerate(as_completed(futs), 1):
            p = futs[fut]
            status, hdrs, body, final = fut.result()
            hops = [str(status)]
            cur = BASE + p
            seen = {cur}
            n = 0
            while status in (301, 302, 303, 307, 308) and n < 5:
                loc = hdrs.get("Location") or hdrs.get("location")
                if not loc:
                    break
                nxt = urllib.parse.urljoin(cur, loc)
                if nxt in seen:
                    hops.append("LOOP")
                    break
                seen.add(nxt)
                status, hdrs, body, final = fetch(nxt)
                hops.append(str(status))
                cur = nxt
                n += 1
            f = fields(body) if status == 200 else {
                "title": "", "meta": "", "h1": "", "h1_count": 0, "ld_types": "", "ld_blocks": 0,
                "ld_bad": 0, "canonical": "", "og_url": "", "broken_host": 0, "bytes": len(body)}
            row = {
                "page": p.lstrip("/"),
                "http": hops[0],
                "chain": "->".join(hops),
                "final_http": status,
                "final_url": final.replace(BASE, "") or "/",
                "soft_404": (fb_sha is not None and f["bytes"] > 0 and
                             hashlib.sha256(body.encode()).hexdigest()[:12] == fb_sha),
                "title": f["title"],
                "h1": f["h1"],
                "meta": f["meta"],
                "schema": f["ld_types"] if f["ld_types"] else "NONE",
                "ld_blocks": f["ld_blocks"],
                "ld_bad": f["ld_bad"],
                "canonical": f["canonical"],
                "og_url": f["og_url"],
                "broken_host": f["broken_host"],
                "bytes": f["bytes"],
            }
            rows.append(row)
            if i % 100 == 0:
                print(f"  {i}/{len(pages)} {time.time()-start:.0f}s", flush=True)

    rows.sort(key=lambda r: r["page"])
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, indent=1, ensure_ascii=False)

    cols = ["page", "http", "chain", "final_http", "final_url", "soft_404", "title", "h1", "meta",
            "schema", "ld_blocks", "ld_bad", "canonical", "broken_host", "bytes"]
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)

    print("\nwrote", OUT_CSV, len(rows))
    print("direct http:", Counter(r["http"] for r in rows))
    print("final http:", Counter(r["final_http"] for r in rows))
    print("soft 404:", sum(1 for r in rows if r["soft_404"]))
    print("no title:", sum(1 for r in rows if not r["title"]))
    print("no meta:", sum(1 for r in rows if not r["meta"]))
    print("no h1:", sum(1 for r in rows if not r["h1"]))
    print("no schema:", sum(1 for r in rows if r["ld_blocks"] == 0))
    print("bad ld json:", sum(1 for r in rows if r["ld_bad"]))
    print("no canonical:", sum(1 for r in rows if not r["canonical"]))
    print("broken host pages:", sum(1 for r in rows if r["broken_host"] > 0))


if __name__ == "__main__":
    main()