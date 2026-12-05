import csv, json, os, re, urllib.request
from collections import Counter, defaultdict

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))


def fetch(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")


def ld_nodes(html):
    nodes = []
    for b in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            j = json.loads(b)
        except Exception:
            continue
        stack = [j]
        while stack:
            n = stack.pop()
            if isinstance(n, dict):
                if n.get("@graph"):
                    stack.extend(n["@graph"])
                else:
                    nodes.append(n)
            elif isinstance(n, list):
                stack.extend(n)
    return nodes


def props(n):
    return set(n.keys())

missing = defaultdict(Counter)
examples = defaultdict(list)
for r in rows:
    slug = r["slug"]
    try:
        html = fetch(slug)
    except Exception as e:
        missing["FETCH"][slug] += 1
        continue
    for n in ld_nodes(html):
        t = n.get("@type")
        if t == "Article":
            for k in ["headline", "author", "datePublished", "image", "mainEntityOfPage"]:
                if k not in n:
                    missing["Article"][k] += 1
                    if len(examples["Article"]) < 12:
                        examples["Article"].append((slug, sorted(n.keys())))
        elif t == "FAQPage":
            if "mainEntity" not in n:
                missing["FAQPage"]["mainEntity"] += 1
                if len(examples["FAQPage"]) < 12:
                    examples["FAQPage"].append((slug, sorted(n.keys())))
            else:
                me = n.get("mainEntity")
                if not isinstance(me, list) or not me:
                    missing["FAQPage"]["mainEntity_empty"] += 1
        elif t == "Organization":
            for k in ["name", "url", "logo"]:
                if k not in n:
                    missing["Organization"][k] += 1

print("Missing props per type:")
for typ, c in missing.items():
    print(" ", typ, dict(c))
print("\nExamples:")
for typ, ex in examples.items():
    print(" ", typ, ex[:6])

print("\n=== sample full blocks ===")
for slug in ["page01-afford.html", "page04-hvac-filter.html", "page22_hvac-furnace-repair.html",
             "page30_home-repair.html", "page100_home-repair.html"]:
    try:
        html = fetch(slug)
    except Exception as e:
        print(slug, "FETCH FAIL", e)
        continue
    nodes = ld_nodes(html)
    print("\n---", slug, "nodes:", len(nodes))
    for n in nodes[:3]:
        print(json.dumps(n, indent=1)[:1200])

print("\n=== count of Article pages by missing image/datePublished ===")
cnt = Counter()
for r in rows:
    if "Article" in r["types"] and "FAQPage" not in r["types"]:
        try:
            nodes = ld_nodes(fetch(r["slug"]))
        except Exception:
            continue
        arts = [n for n in nodes if n.get("@type") == "Article"]
        if not arts:
            cnt["no_article_node"] += 1
            continue
        a = arts[0]
        if "image" not in a:
            cnt["missing_image"] += 1
        if "datePublished" not in a:
            cnt["missing_datePublished"] += 1
        if "author" not in a:
            cnt["missing_author"] += 1
        if "headline" not in a:
            cnt["missing_headline"] += 1
print(cnt)