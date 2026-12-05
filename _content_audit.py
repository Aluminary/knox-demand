import csv, html as ht, json, re, unicodedata, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r["path"] for r in rows if r["fallback"] != "True"]

def get(path):
    req = urllib.request.Request(BASE + "/" + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return path, r.read().decode("utf-8", "ignore")
    except Exception:
        return path, ""

def stats(path, html):
    if not html:
        return {"path": path, "words": 0, "text_hash": "", "title": ""}
    h = re.sub(r"<script.*?</script>", " ", html, flags=re.S | re.I)
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<[^>]+>", " ", h)
    text = re.sub(r"\s+", " ", ht.unescape(h)).strip()
    words = len(re.findall(r"\w+", text))
    norm = re.sub(r"\W+", " ", text.lower()).strip()
    return {"path": path, "words": words, "text_hash": str(abs(hash(norm))), "title": re.search(r"<title>(.*?)</title>", html, re.S | re.I).group(1).strip()[:80]}

out = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(lambda p: stats(*get(p)), real)):
        out.append(r)
        if (i + 1) % 200 == 0:
            print("done", i + 1, flush=True)

json.dump(out, open("_content_audit.json", "w"), indent=1)
wc = [r["words"] for r in out]
print("\npages:", len(out))
print("word min/median/max:", min(wc), sorted(wc)[len(wc)//2], max(wc))
for thresh in (150, 200, 300, 500, 800):
    print(f"  under {thresh} words:", sum(1 for x in wc if x < thresh))
print("exact duplicate bodies:", len(out) - len({r["text_hash"] for r in out}))
print("empty pages:", sum(1 for r in out if r["words"] == 0))
print("\nshortest 10:")
for r in sorted(out, key=lambda x: x["words"])[:10]:
    print(f"  {r['words']:4} {r['path']}")