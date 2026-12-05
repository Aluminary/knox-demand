import json, re, urllib.request, hashlib
from collections import defaultdict, Counter
BASE = "https://5cd66aa1.knox-demand.pages.dev"
si = json.load(open("/tmp/si.json"))["pages"]
slugs = [p["slug"] for p in si]

def body_text(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0 audit"})
    b = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    m = re.search(r"<body[^>]*>(.*)</body>", b, re.S | re.I)
    t = m.group(1) if m else b
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t

rows = []
for i, s in enumerate(slugs, 1):
    try:
        t = body_text(s)
        rows.append({"slug": s, "chars": len(t), "words": len(t.split()), "hash": hashlib.md5(t.encode()).hexdigest()})
    except Exception as e:
        rows.append({"slug": s, "chars": 0, "words": 0, "hash": "ERR"})
    if i % 100 == 0:
        print("done", i, flush=True)

json.dump(rows, open("_audit_run3/text_stats.json", "w"), indent=1)
hyphen = [r for r in rows if re.match(r"page\d+-", r["slug"])]
under = [r for r in rows if re.match(r"page\d+_", r["slug"])]
print("hyphen", len(hyphen), "chars avg", round(sum(r["chars"] for r in hyphen)/len(hyphen)) if hyphen else 0)
print("underscore", len(under), "chars avg", round(sum(r["chars"] for r in under)/len(under)) if under else 0)
print("all avg", round(sum(r["chars"] for r in rows)/len(rows)))
print("under words <200:", sum(1 for r in under if r["words"] < 200), "of", len(under))
print("hyphen words <500:", sum(1 for r in hyphen if r["words"] < 500), "of", len(hyphen))
# exact duplicate text
h = defaultdict(list)
for r in rows:
    h[r["hash"]].append(r["slug"])
dups = {k: v for k, v in h.items() if len(v) > 1}
print("exact duplicate text groups:", len(dups), "pages involved:", sum(len(v) for v in dups.values()))
for k, v in list(dups.items())[:10]:
    print("  ", len(v), v[:6])
print("\nhyphen pages:")
for r in sorted(hyphen, key=lambda x: x["slug"]):
    print(r["slug"], r["chars"])