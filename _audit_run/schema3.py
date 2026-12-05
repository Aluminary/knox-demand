import urllib.request, json, re, collections
from concurrent.futures import ThreadPoolExecutor

HOST = "https://5cd66aa1.knox-demand.pages.dev"
pages = json.load(open("_audit_run/si.json", encoding="utf-8"))["pages"]

def get(path):
    try:
        req = urllib.request.Request(HOST + path, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return ""

def scan(slug):
    path = "/" if slug in ("index.html", "") else "/" + slug
    html = get(path)
    out = {"slug": slug, "blocks": 0, "doublehost": 0, "article": 0, "article_img": 0,
           "article_head": 0, "article_date": 0, "faq": 0, "faq_q": 0, "faq_bad": 0,
           "types": []}
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            o = json.loads(m.group(1))
        except Exception:
            continue
        if not isinstance(o, dict):
            continue
        out["blocks"] += 1
        out["types"].append(o.get("@type"))
        s = json.dumps(o)
        if "https://https://" in s:
            out["doublehost"] += 1
        t = o.get("@type")
        if t == "Article":
            out["article"] += 1
            if o.get("image"): out["article_img"] += 1
            if o.get("headline"): out["article_head"] += 1
            if o.get("datePublished"): out["article_date"] += 1
        elif t == "FAQPage":
            out["faq"] += 1
            me = o.get("mainEntity") or []
            out["faq_q"] += len(me)
            if not me: out["faq_bad"] += 1
    return out

res = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for r in ex.map(lambda p: scan(p["slug"]), pages):
        res.append(r)

json.dump(res, open("_audit_run/schema2.json", "w"))
print("pages:", len(res), "| blocks:", sum(r["blocks"] for r in res))
print("blocks with double host:", sum(r["doublehost"] for r in res))
print("pages with >=1 double-host block:", sum(1 for r in res if r["doublehost"]))
print("\nArticle blocks:", sum(r["article"] for r in res))
print("  with headline:", sum(r["article_head"] for r in res))
print("  with datePublished:", sum(r["article_date"] for r in res))
print("  with image:", sum(r["article_img"] for r in res))
print("\nFAQPage blocks:", sum(r["faq"] for r in res), "| questions:", sum(r["faq_q"] for r in res), "| without mainEntity:", sum(r["faq_bad"] for r in res))
print("\ntypes:", collections.Counter(t for r in res for t in r["types"]))
print("\npages with double host (first 15):")
for r in res:
    if r["doublehost"]:
        print("  ", r["slug"], r["doublehost"], "/", r["blocks"])