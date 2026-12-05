import json, os, re, sys, html, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
SI = "/tmp/si.json"
OUT = "_audit_run3/results.json"

class P:
    pass

def parse(html_text):
    p = P()
    m = re.search(r"<title[^>]*>(.*?)</title>", html_text, re.S | re.I)
    p.title = html.unescape(m.group(1)).strip() if m else None
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\'][^>]*>',
                  html_text, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']',
                      html_text, re.S | re.I)
    p.meta = html.unescape(m.group(1)).strip() if m else None
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html_text, re.S | re.I)
    if m:
        txt = re.sub(r"<[^>]+>", " ", m.group(1))
        p.h1 = html.unescape(re.sub(r"\s+", " ", txt)).strip()
    else:
        p.h1 = None
    blocks = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html_text, re.S | re.I)
    p.ld_blocks = len(blocks)
    p.ld_types = []
    p.ld_errors = 0
    for b in blocks:
        try:
            d = json.loads(html.unescape(b).strip())
        except Exception:
            p.ld_errors += 1
            continue
        if isinstance(d, dict):
            t = d.get("@type")
            if isinstance(t, list):
                p.ld_types.extend(t)
            elif t:
                p.ld_types.append(t)
        elif isinstance(d, list):
            for x in d:
                if isinstance(x, dict) and x.get("@type"):
                    p.ld_types.append(x["@type"] if isinstance(x["@type"], str) else str(x["@type"]))
    p.og = len(re.findall(r'<meta[^>]+property=["\']og:', html_text, re.I))
    p.canonical = bool(re.search(r'<link[^>]+rel=["\']canonical', html_text, re.I))
    return p

def fetch(slug):
    url = BASE + "/" + slug
    p = P()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 SEO audit"})
        with urllib.request.urlopen(req, timeout=25) as r:
            p.status = r.getcode()
            ctype = r.headers.get("Content-Type", "")
            body = r.read().decode("utf-8", "ignore")
        p.url = r.geturl()
        p.size = len(body)
        p.ctype = ctype
        parsed = parse(body)
        p.title, p.meta, p.h1 = parsed.title, parsed.meta, parsed.h1
        p.ld_blocks, p.ld_types, p.ld_errors = parsed.ld_blocks, parsed.ld_types, parsed.ld_errors
        p.og, p.canonical = parsed.og, parsed.canonical
        p.error = None
    except urllib.error.HTTPError as e:
        p.status = e.code; p.error = f"HTTP {e.code}"
        p.title = p.meta = p.h1 = None
        p.ld_blocks = p.og = p.canonical = 0; p.ld_types = []; p.ld_errors = 0
    except Exception as e:
        p.status = 0; p.error = type(e).__name__ + ": " + str(e)[:100]
        p.title = p.meta = p.h1 = None
        p.ld_blocks = p.og = p.canonical = 0; p.ld_types = []; p.ld_errors = 0
    return {"slug": slug, "url": url, **p.__dict__}

if __name__ == "__main__":
    d = json.load(open(SI))
    pages = d["pages"]
    slugs = [x["slug"] for x in pages]
    print("checking", len(slugs), "slugs", flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(fetch, s): s for s in slugs}
        for i, f in enumerate(as_completed(futs), 1):
            results.append(f.result())
            if i % 100 == 0:
                print("  done", i, flush=True)
    json.dump(results, open(OUT, "w"), indent=1)
    bad = [r for r in results if r["status"] != 200]
    print("done. non-200:", len(bad))
    for r in bad[:40]:
        print("BAD", r["slug"], r["status"], r.get("error"))