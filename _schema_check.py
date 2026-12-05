import csv, json, os, re, urllib.request, urllib.error
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
by_slug = {r["slug"]: r for r in rows}
print("page18-plumbing row:", json.dumps(by_slug.get("page18-plumbing.html"), indent=1)[:1200])


def fetch(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": UA})
    r = urllib.request.urlopen(req, timeout=25)
    return r.read().decode("utf-8", "replace")


def blocks(html):
    return re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S | re.I)


def summary(b):
    out = []
    for x in b:
        try:
            j = json.loads(x)
        except Exception:
            out.append("BADJSON")
            continue
        nodes = j if isinstance(j, list) else [j]
        for n in nodes:
            if isinstance(n, dict):
                if n.get("@graph"):
                    for g in n["@graph"]:
                        if isinstance(g, dict):
                            out.append(str(g.get("@type")))
                else:
                    out.append(str(n.get("@type")))
    return out


print("\n=== page18-plumbing blocks ===")
h = fetch("page18-plumbing.html")
print("blocks:", len(blocks(h)), "types:", summary(blocks(h)))
for i, b in enumerate(blocks(h)):
    print("block", i, "len", len(b), "head:", b[:300].replace("\n", " "))

print("\n=== FAQPage pages: mainEntity present? ===")
faq = [r for r in rows if "FAQPage" in r["types"]]
print("FAQ pages:", len(faq))
for r in faq[:25]:
    h = fetch(r["slug"])
    bs = blocks(h)
    has_main = any('"mainEntity"' in b and '"Question"' in b for b in bs)
    print(f'{r["slug"]} | blocks={len(bs)} | mainEntityQ={has_main} | types={r["types"]}')

print("\n=== Article pages missing key props (sample 20) ===")
arts = [r for r in rows if "Article" in r["types"] and "FAQPage" not in r["types"]]
print("article pages:", len(arts))
miss = {"headline": 0, "image": 0, "datePublished": 0, "author": 0, "articleBody": 0}
examples = []
for r in arts[:300]:
    h = fetch(r["slug"])
    bs = blocks(h)
    txt = " ".join(bs)
    for k in miss:
        if f'"{k}"' not in txt:
            miss[k] += 1
            if len(examples) < 10:
                examples.append((r["slug"], k))
print("missing prop counts (first 300 articles):", miss)
print("examples:", examples[:10])

print("\n=== all 17 malformed-URL pages: block types ===")
for r in rows:
    if "https://https://" in fetch(r["slug"]):
        h = fetch(r["slug"])
        print(r["slug"], "| blocks", len(blocks(h)), "| types", summary(blocks(h)))