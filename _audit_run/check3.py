#!/usr/bin/env python3
"""Precise search-index coverage + canonical/robots/sitemap checks on the live site."""
import json
import re
import urllib.error
import urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"


class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


op = urllib.request.build_opener(NR)


def get(path, timeout=30):
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
        with op.open(req, timeout=timeout) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", "") if e.headers else "", e.read().decode("utf-8", "replace")
    except Exception as e:
        return "ERR", "", str(e)


# --- live pages (post-redirect), excluding homepage fallback
rows = json.load(open("_audit_run/final_5cd66aa1.json", encoding="utf-8"))
fallback = {r["page"] for r in rows if r["is_fallback"]}
real = {r["page"] for r in rows if not r["is_fallback"]}
print("real pages served (200 after redirect, not fallback):", len(real))
print("fallback pages:", len(fallback))

# --- search index
st, ct, body = get("/search-index.json")
idx = json.loads(body)
pages = idx.get("pages", idx) if isinstance(idx, dict) else idx
idx_slugs = {p["slug"] for p in pages}
print("\nsearch-index entries:", len(idx_slugs), "ct:", ct)

print("\nin index, not a real page:", len(idx_slugs - real))
for s in sorted(idx_slugs - real)[:20]:
    print("   ", s)
print("real pages not in index:", len(real - idx_slugs))
for s in sorted(real - idx_slugs)[:20]:
    print("   ", s)

# index entry fields
print("\nindex entry keys:", sorted(pages[0].keys()))
print("index entries with empty title:", sum(1 for p in pages if not p.get("title")))
print("index entries with empty description:", sum(1 for p in pages if not p.get("description")))

# --- canonical sample on live pages
print("\n=== canonical samples ===")
for slug in ["page01-afford", "page04-hvac-filter", "search", "index"]:
    st, ct, b = get("/" + slug + ".html")
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', b, re.I)
    print(f"{slug}.html -> {st}: {m.group(1) if m else 'NO CANONICAL'}")

# --- sitemap / robots
print("\n=== sitemap.xml ===")
st, ct, b = get("/sitemap.xml")
print("status:", st, "ct:", ct, "len:", len(b))
print("is xml:", b.lstrip().lower().startswith("<?xml"))
print(b[:300])

print("\n=== robots.txt ===")
st, ct, b = get("/robots.txt")
print("status:", st, "ct:", ct, "len:", len(b))
print("is text:", "text" in ct.lower())
print(b[:400])

print("\n=== alternate sitemaps ===")
for alt in ["/sitemap_index.xml", "/sitemap-index.xml", "/sitemap.xml.gz", "/sitemap/0.xml"]:
    st, ct, b = get(alt)
    print(f"{alt}: {st} {ct[:40]} len={len(b)}")