#!/usr/bin/env python3
"""Crawl all Knox Demand pages: direct status, redirect chain, final content, SEO fields."""
import csv
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from html import unescape

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = "content"
OUT_CSV = "_audit_run/final_5cd66aa1.csv"
OUT_JSON = "_audit_run/final_5cd66aa1.json"
UA = "Mozilla/5.0 (compatible; SEOAudit/1.0)"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirect)


def fetch(url, timeout=25):
    """Return (status, headers_dict, body, final_url) WITHOUT following redirects."""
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
    rec = {}
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    rec["title"] = clean(m.group(1)) if m else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description[\'"]', html, re.S | re.I)
    rec["meta"] = unescape(m.group(1)).strip() if m else ""
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    rec["h1_count"] = len(h1s)
    rec["h1"] = clean(h1s[0]) if h1s else ""
    blocks = re.findall(r"<script[^>]+type=[\"']application/ld\+json[\"'][^>]*>(.*?)</script>",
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
    rec["sha"] = hashlib.sha256(html.encode()).hexdigest()[:12]
    rec["bytes"] = len(html)
    return rec


def main():
    files = sorted(f for f in os.listdir(ROOT) if f.endswith(".html"))
    pages = ["/" + f for f in files]
    print("pages:", len(pages), flush=True)

    # fallback signature = body of a guaranteed-missing page
    st, hdrs, fb, _ = fetch(BASE + "/no-such-page-xyz.html")
    fb_sha = hashlib.sha256(fb.encode()).hexdigest()[:12] if st == 200 else None
    print("fallback status:", st, "sha:", fb_sha, flush=True)

    rows = []
    start = time.time()
    with ThreadPoolExecutor(max_workers=20) as ex:
        futs = {ex.submit(fetch, BASE + p): p for p in pages}
        for i, fut in enumerate(as_completed(futs), 1):
            p = futs[fut]
            status, hdrs, body, final = fut.result()
            hops = [f"{status}"]
            # follow up to 5 hops manually
            seen_urls = set()
            cur_url = BASE + p
            n = 0
            while status in (301, 302, 303, 307, 308) and n < 5:
                loc = hdrs.get("Location") or hdrs.get("location")
                if not loc:
                    break
                nxt = urllib.parse.urljoin(cur_url, loc)
                if nxt in seen_urls:
                    hops.append("LOOP")
                    break
                seen_urls.add(nxt)
                status, hdrs, body, final = fetch(nxt)
                hops.append(f"{status}")
                cur_url = nxt
                n += 1
            if isinstance(status, int) and status == 200:
                f = fields(body)
            else:
                f = {"title": "", "meta": "", "h1": "", "h1_count": 0, "ld_blocks": 0,
                     "ld_types": "", "ld_bad": 0, "canonical": "", "sha": "", "bytes": len(body)}
            row = {
                "page": p.lstrip("/"),
                "direct_status": hops[0],
                "chain": "->".join(hops),
                "final_status": status,
                "final_url": final.replace(BASE, "") or "/",
                "is_fallback": (fb_sha is not None and f.get("sha") == fb_sha),
                "title": f.get("title", ""),
                "h1": f.get("h1", ""),
                "h1_count": f.get("h1_count", 0),
                "meta": f.get("meta", ""),
                "ld_types": f.get("ld_types", ""),
                "ld_blocks": f.get("ld_blocks", 0),
                "ld_bad": f.get("ld_bad", 0),
                "canonical": f.get("canonical", ""),
                "sha": f.get("sha", ""),
                "bytes": f.get("bytes", 0),
            }
            rows.append(row)
            if i % 100 == 0:
                print(f"  {i}/{len(pages)} {time.time()-start:.0f}s", flush=True)

    rows.sort(key=lambda r: r["page"])
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, indent=1, ensure_ascii=False)

    cols = ["page", "direct_status", "chain", "final_status", "final_url", "is_fallback",
            "title", "h1", "meta", "ld_types", "ld_blocks", "ld_bad", "canonical", "sha", "bytes"]
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)

    print("\nwrote", OUT_CSV, len(rows))
    print("direct statuses:", {})
    from collections import Counter
    print(Counter(r["direct_status"] for r in rows))
    print("final statuses:", Counter(r["final_status"] for r in rows))
    print("fallback (soft 404):", sum(1 for r in rows if r["is_fallback"]))
    print("no title:", sum(1 for r in rows if not r["title"]))
    print("no meta:", sum(1 for r in rows if not r["meta"]))
    print("no h1:", sum(1 for r in rows if not r["h1"]))
    print("no ld:", sum(1 for r in rows if not r["ld_types"]))
    print("ld bad:", sum(1 for r in rows if r["ld_bad"]))
    print("multi h1:", sum(1 for r in rows if r["h1_count"] > 1))


if __name__ == "__main__":
    import urllib.parse
    main()