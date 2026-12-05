import urllib.request, urllib.error, re, json, os
from concurrent.futures import ThreadPoolExecutor

HOST = "https://5cd66aa1.knox-demand.pages.dev"
pages = json.load(open("_audit_run/si.json", encoding="utf-8"))["pages"]

def get(path):
    try:
        req = urllib.request.Request(HOST + path, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return -1, ""

def analyze(slug):
    path = "/" if slug in ("index.html", "") else "/" + slug
    st, html = get(path)
    if not html:
        return {"slug": slug, "status": st}
    title = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    title = re.sub(r"\s+", " ", title.group(1)).strip() if title else ""
    metas = re.findall(r'<meta\s+name="description"\s+content="(.*?)"', html, re.S | re.I)
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    h1 = re.sub(r"\s+", " ", h1s[0]).strip() if h1s else ""
    lds = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I)
    types, invalid = [], 0
    for ld in lds:
        try:
            o = json.loads(ld)
            t = o.get("@type") if isinstance(o, dict) else "List"
            types.append("/".join(t) if isinstance(t, list) else str(t))
        except Exception:
            invalid += 1
    can = re.findall(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"', html, re.I)
    ogt = len(re.findall(r'<meta[^>]*property="og:type"', html, re.I))
    mdcount = len(metas)
    return {
        "slug": slug, "status": st, "title": title, "tlen": len(title),
        "meta": metas[0] if metas else "", "mlen": len(metas[0]) if metas else 0,
        "mdcount": mdcount, "h1": h1, "h1count": len(h1s),
        "ld": len(lds), "types": types, "invalid": invalid,
        "canon": can[0] if can else "", "cancount": len(can), "ogtype": ogt,
    }

out = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(lambda p: analyze(p["slug"]), pages), 1):
        out.append(r)
        if i % 150 == 0:
            print(" ", i, flush=True)

json.dump(out, open("_audit_run/full.json", "w"), indent=1)
print("done:", len(out))