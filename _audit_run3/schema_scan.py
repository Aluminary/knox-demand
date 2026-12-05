import json, re, os, sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, "_audit_run3")
from audit_fetch import BASE

d = json.load(open("/tmp/si.json"))
slugs = [p["slug"] for p in d["pages"]]

def scan(slug):
    url = BASE + "/" + slug
    out = {"slug": slug}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 audit"})
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read().decode("utf-8", "ignore")
        out["status"] = r.getcode()
    except Exception as e:
        out["status"] = 0; out["err"] = str(e); return out
    blocks = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', b, re.S | re.I)
    out["blocks"] = len(blocks)
    out["malformed"] = 0
    out["double_domain"] = 0
    out["urls"] = []
    for blk in blocks:
        s = blk
        if "https://https://" in s or "pages.dev.knox-demand.pages.dev" in s:
            out["double_domain"] += 1
        try:
            j = json.loads(blk.strip())
        except Exception:
            continue
        vals = []
        def walk(x):
            if isinstance(x, dict):
                for k, v in x.items():
                    if k in ("@id", "url", "mainEntityOfPage", "documentLocation") and isinstance(v, str):
                        vals.append(v)
                    walk(v)
            elif isinstance(x, list):
                for y in x: walk(y)
        walk(j)
        out["urls"].extend(vals)
    out["malformed_urls"] = [u for u in out["urls"] if "https://https://" in u or "pages.dev.knox-demand.pages.dev" in u]
    return out

results = []
with ThreadPoolExecutor(max_workers=16) as ex:
    futs = {ex.submit(scan, s): s for s in slugs}
    for i, f in enumerate(as_completed(futs), 1):
        results.append(f.result())
        if i % 100 == 0:
            print("done", i, flush=True)

json.dump(results, open("_audit_run3/schema_scan.json", "w"), indent=1)
print("pages", len(results))
print("double_domain blocks:", sum(r.get("double_domain", 0) for r in results))
print("pages with malformed urls:", sum(1 for r in results if r.get("malformed_urls")))
print("blocks dist:", __import__("collections").Counter(r.get("blocks") for r in results))
for r in results:
    if r.get("malformed_urls"):
        print("MALFORMED", r["slug"], r["malformed_urls"][0][:200])
        break