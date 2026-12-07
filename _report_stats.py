import json, os, re
from collections import Counter

root = r"C:\Users\Nathans first comput\knox"
data = json.load(open(os.path.join(root, "_audit_dec06_full.json"), encoding="utf-8"))
indexed = [s for s in data if not s.startswith(("about", "browse", "glossary", "privacy", "search.html", "page08-", "page500-", "page501-"))]

print("pages audited:", len(data))
print("indexed slugs:", len(indexed))
ok = [s for s in indexed if data[s]["status"] == 200]
print("200:", len(ok), "/", len(indexed))
print("non-200:", [(s, data[s]["status"]) for s in indexed if data[s]["status"] != 200])

def field(s, k):
    p = data[s].get("p")
    return p.get(k) if p else None

print("no title:", [s for s in indexed if not field(s, "title")])
print("no h1:", [s for s in indexed if not field(s, "h1")])
print("h1 count != 1:", [(s, field(s, "h1n")) for s in indexed if field(s, "h1n") != 1])
print("meta 0/len0:", [s for s in indexed if not field(s, "meta")])
ml = [len(field(s, "meta") or "") for s in indexed]
print("meta avg %.0f min %d max %d | <150: %d | 150-160: %d | >160: %d" % (
    sum(ml)/len(ml), min(ml), max(ml), sum(1 for n in ml if n < 150), sum(1 for n in ml if 150 <= n <= 160), sum(1 for n in ml if n > 160)))
tl = [len(field(s, "title") or "") for s in indexed]
print("title avg %.0f min %d max %d | >60: %d | <30: %d" % (
    sum(tl)/len(tl), min(tl), max(tl), sum(1 for n in tl if n > 60), sum(1 for n in tl if n < 30)))
print("no schema:", [s for s in indexed if not field(s, "blocks")])
print("bad jsonld:", [s for s in indexed if field(s, "bad")])
print("canonical count:", sum(1 for s in indexed if field(s, "canon")))
print("soft404:", [s for s in indexed if data[s]["soft"]])
print("x-robots:", set(data[s]["xrobots"] for s in indexed))

titles = Counter(field(s, "title") for s in indexed)
print("distinct titles:", len(titles), "pages in duplicate groups:", sum(n for n in titles.values() if n > 1))
print("top dupes:", titles.most_common(3))

print("\n-- 8 core pages --")
for s in ["about.html", "browse.html", "glossary.html", "privacy.html", "search.html", "page08-electrical.html",
          "page500-story-home-journey.html", "page501-story-home-fixes-planting.html"]:
    d = data.get(s)
    if not d:
        print(s, "NOT FETCHED")
        continue
    p = d["p"]
    print(f'{s:45} {d["status"]} soft={d["soft"]} title={(p or {}).get("title","")[:60]!r} meta={len((p or {}).get("meta") or "")} canon={bool((p or {}).get("canon"))} h1n={(p or {}).get("h1n")}')

print("\n-- content/ pages vs index --")
content = {f for f in os.listdir(os.path.join(root, "content")) if f.endswith(".html")}
print("content html:", len(content), "in index:", len(content & set(data)), "not in index:", len(content - set(data)))
for f in sorted(content - set(data))[:10]:
    print("   ", f)
