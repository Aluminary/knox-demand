import json, re, os, glob, hashlib, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(path, timeout=25):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.geturl(), e.read()
        except Exception:
            return e.code, e.geturl(), b""

print("=== random path fallback test ===")
for p in ["/this-page-does-not-exist-xyz123", "/page08-electrical", "/page100_exterior-exterior-repair-cost"]:
    s, f, b = get(p)
    print(p, s, len(b), hashlib.md5(b).hexdigest()[:12], "HOMEPAGE" if hashlib.md5(b).hexdigest() == hashlib.md5(get("/")[2]).hexdigest() else "distinct")

si = json.load(open("/tmp/si.json"))["pages"]
print("\nSI entries:", len(si))

def audit(slug):
    url = BASE + "/" + slug
    try:
        st, fin, body = get("/" + slug)
    except Exception as e:
        return {"slug": slug, "status": "ERR", "error": str(e)}
    t = body.decode("utf-8", "replace")
    title = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", t, re.S | re.I)
    meta = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', t, re.I | re.S)
    bare = bool(re.search(r'(?<!<)name="description"', t))
    broken_meta = bool(re.search(r'(?<!<)name="description"', t)) and not meta
    lds = re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', t, re.S | re.I)
    types, bad_json, doubled = [], 0, []
    for block in lds:
        try:
            obj = json.loads(block)
        except Exception:
            bad_json += 1
            continue
        items = obj if isinstance(obj, list) else [obj]
        for o in items:
            if isinstance(o, dict):
                types.append(o.get("@type"))
                blob = json.dumps(o)
                if "https://https://" in blob:
                    doubled.append(o.get("@type"))
    return {
        "slug": slug, "status": st, "final": fin.replace(BASE, ""), "bytes": len(body),
        "title": " ".join(title.group(1).split()) if title else "",
        "h1": " ".join(re.sub(r"<[^>]+>", "", h1s[0]).split()) if h1s else "",
        "h1_count": len(h1s),
        "meta": " ".join(meta.group(1).split()) if meta else "",
        "bare_meta_tag": bare,
        "broken_meta": broken_meta,
        "ld_blocks": len(lds), "ld_bad_json": bad_json, "ld_types": types,
        "doubled_domain": doubled,
        "md5": hashlib.md5(body).hexdigest(),
    }

home_md5 = hashlib.md5(get("/")[2]).hexdigest()
res = []
with ThreadPoolExecutor(max_workers=16) as ex:
    for r in ex.map(audit, [p["slug"] for p in si]):
        r["fallback"] = r.get("md5") == home_md5
        res.append(r)

json.dump(res, open("_audit_seo2_full.json", "w"), indent=1)
print("audited:", len(res))
print("status:", {s: sum(1 for r in res if r.get("status") == s) for s in set(str(r.get("status")) for r in res)})
print("fallback:", sum(1 for r in res if r.get("fallback")))
print("broken meta tag:", sum(1 for r in res if r.get("broken_meta")))
print("no meta:", sum(1 for r in res if not r.get("meta")))
print("no title:", sum(1 for r in res if not r.get("title")))
print("no h1:", sum(1 for r in res if not r.get("h1")))
print("h1 != 1:", [(r["slug"], r["h1_count"]) for r in res if r.get("h1_count") != 1][:10])
print("ld bad json:", sum(1 for r in res if r.get("ld_bad_json")))
print("doubled domain pages:", sum(1 for r in res if r.get("doubled_domain")))
print("no BreadcrumbList:", sum(1 for r in res if "BreadcrumbList" not in (r.get("ld_types") or [])))
print("no Organization:", sum(1 for r in res if "Organization" not in (r.get("ld_types") or [])))
print("no Article/FAQPage:", sum(1 for r in res if not ({"Article", "FAQPage"} & set(r.get("ld_types") or []))))
print("title <30:", sum(1 for r in res if 0 < len(r.get("title") or "") < 30))
print("title >60:", sum(1 for r in res if len(r.get("title") or "") > 60))
print("meta <100:", sum(1 for r in res if 0 < len(r.get("meta") or "") < 100))
print("meta >180:", sum(1 for r in res if len(r.get("meta") or "") > 180))
print("ld blocks != 1:", [(r["slug"], r["ld_blocks"]) for r in res if r.get("ld_blocks") != 1][:10])