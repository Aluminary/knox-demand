#!/usr/bin/env python3
"""Canonical on extensionless pages, search-index description quality, robots content."""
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
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return "ERR", str(e)


print("=== canonical on extensionless pages ===")
for slug in ["page01-afford", "page04-hvac-filter", "page21-mattress", "search", "about"]:
    st, b = get("/" + slug)
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', b, re.I)
    print(f"/{slug:<28} {st}: {m.group(1) if m else 'NONE'}")

print("\n=== title/meta sample extensionless ===")
for slug in ["page01-afford", "page04-hvac-filter"]:
    st, b = get("/" + slug)
    t = re.search(r"<title[^>]*>(.*?)</title>", b, re.S | re.I)
    d = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', b, re.S | re.I)
    print(f"/{slug}: title={t.group(1).strip()[:80] if t else None!r}")
    print(f"   meta={d.group(1).strip()[:100] if d else None!r}")

print("\n=== search-index descriptions ===")
st, b = get("/search-index.json")
idx = json.loads(b)
pages = idx.get("pages", idx)
empty = [p for p in pages if not (p.get("description") or "").strip()]
print("entries:", len(pages), "empty description:", len(empty))
print("sample non-empty:")
for p in [x for x in pages if (x.get("description") or "").strip()][:3]:
    print("  ", p["slug"], "->", p["description"][:110])
print("sample empty:", [p["slug"] for p in empty[:5]])

print("\n=== robots.txt body (first 300) ===")
st, b = get("/robots.txt")
print(repr(b[:300]))

print("\n=== does any page link to sitemap/robots correctly ===")
st, b = get("/page01-afford")
for pat in [r'<link[^>]+rel=["\']sitemap["\'][^>]*>', r'href=["\'](/robots\.txt)["\']']:
    m = re.search(pat, b, re.I)
    print(pat[:30], "->", m.group(0)[:160] if m else "NONE")