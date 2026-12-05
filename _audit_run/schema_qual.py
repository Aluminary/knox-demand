import urllib.request, urllib.error, re, json, collections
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

def check(slug):
    path = "/" if slug in ("index.html", "") else "/" + slug
    html = get(path)
    out = {"slug": slug, "blocks": 0, "article": 0, "faq": 0, "article_incomplete": 0, "faq_incomplete": 0}
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            o = json.loads(m.group(1))
        except Exception:
            continue
        if not isinstance(o, dict):
            continue
        out["blocks"] += 1
        t = o.get("@type")
        if t == "Article":
            out["article"] += 1
            if not (o.get("headline") and o.get("image") and o.get("datePublished")):
                out["article_incomplete"] += 1
        elif t == "FAQPage":
            out["faq"] += 1
            if not o.get("mainEntity"):
                out["faq_incomplete"] += 1
    return out

res = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for r in ex.map(lambda p: check(p["slug"]), pages):
        res.append(r)

json.dump(res, open("_audit_run/schema.json", "w"))
print("pages:", len(res))
print("total blocks:", sum(r["blocks"] for r in res))
print("Article blocks:", sum(r["article"] for r in res), "| incomplete:", sum(r["article_incomplete"] for r in res))
print("FAQPage blocks:", sum(r["faq"] for r in res), "| incomplete:", sum(r["faq_incomplete"] for r in res))
print("pages with zero blocks:", [r["slug"] for r in res if r["blocks"] == 0])
print("\nArticle pages missing headline/image/datePublished (sample):")
for r in res:
    if r["article_incomplete"]:
        print("  ", r["slug"], r["article_incomplete"], "/", r["article"])