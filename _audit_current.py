import json, os, re, sys, urllib.request, urllib.parse, urllib.error
from concurrent.futures import ThreadPoolExecutor
from html import unescape

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO audit/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return r.status, body.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, "ERR:%s" % e

def pat(pat, text, flags=re.S|re.I):
    m = re.search(pat, text, flags)
    return unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""

def audit_one(slug):
    url = BASE + "/" + slug
    st, html = fetch(url)
    d = {
        "slug": slug,
        "status": st,
        "title": pat(r"<title[^>]*>(.*?)</title>", html),
        "meta": pat(r'<meta[^>]*name=["\']description["\'][^>]*content=["\'](.*?)["\']', html),
        "h1": pat(r"<h1[^>]*>(.*?)</h1>", html),
        "h1_count": len(re.findall(r"<h1[\s>]", html, re.I)),
        "ld_blocks": len(re.findall(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>', html, re.I)),
        "ld_valid": 0,
        "ld_types": [],
        "canonical": pat(r'<link[^>]*rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html),
        "og": "og:title" in html,
    }
    if st == 200 and "<html" in html.lower():
        for m in re.finditer(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S|re.I):
            raw = m.group(1).strip()
            try:
                obj = json.loads(raw)
                d["ld_valid"] += 1
                types = obj.get("@type") if isinstance(obj, dict) else None
                if isinstance(types, list):
                    d["ld_types"].extend(types)
                elif types:
                    d["ld_types"].append(types)
            except Exception:
                d["ld_types"].append("INVALID_JSON")
    return d

def main():
    # page list: search-index.json slugs + local root html files
    si_path = os.path.join(ROOT, "search-index.json")
    si_slugs = set()
    try:
        si = json.load(open(si_path, encoding="utf-8"))
        si_slugs = {p["slug"] for p in si["pages"] if p.get("slug")}
        print("search-index pages:", len(si_slugs))
    except Exception as e:
        print("search-index error:", e)

    local = {f for f in os.listdir(ROOT) if f.lower().endswith(".html")}
    print("local root html:", len(local))
    slugs = sorted(si_slugs | local)
    print("union:", len(slugs))

    with ThreadPoolExecutor(max_workers=24) as ex:
        results = list(ex.map(audit_one, slugs))

    json.dump(results, open(os.path.join(ROOT, "_audit_current.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    bad = [r for r in results if r["status"] != 200]
    print("non-200:", len(bad))
    for r in bad[:40]:
        print("  ", r["status"], r["slug"])

    missing_meta = [r for r in results if r["status"] == 200 and not r["meta"]]
    no_title = [r for r in results if r["status"] == 200 and not r["title"]]
    no_h1 = [r for r in results if r["status"] == 200 and not r["h1"]]
    no_ld = [r for r in results if r["status"] == 200 and r["ld_blocks"] == 0]
    invalid = [r for r in results if "INVALID_JSON" in r["ld_types"]]
    multi_h1 = [r for r in results if r["h1_count"] > 1]
    for name, arr in [("missing meta", missing_meta), ("missing title", no_title), ("missing h1", no_h1), ("no json-ld", no_ld), ("invalid ld", invalid), ("multi h1", multi_h1)]:
        print(f"{name}: {len(arr)}", [x['slug'] for x in arr[:10]] if arr else "")

    # index vs live
    live_slugs = {r["slug"] for r in results if r["status"] == 200}
    print("in search-index not live:", sorted(si_slugs - live_slugs))
    print("local html not in search-index:", len(local - si_slugs))
    print("not indexed sample:", sorted(local - si_slugs)[:20])

    # schema sample
    for r in results[:3]:
        print("SAMPLE", r["slug"], r["status"], r["ld_types"])

if __name__ == "__main__":
    main()