import csv, re, hashlib, requests
from bs4 import BeautifulSoup
from collections import Counter, defaultdict

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = list(csv.DictReader(open("_audit_5cd66aa1_20261205_final.csv", encoding="utf-8-sig")))

def body_stats(html):
    s = BeautifulSoup(html, "html.parser")
    for t in s(["script", "style", "noscript"]):
        t.decompose()
    text = re.sub(r"\s+", " ", s.get_text(" ", strip=True))
    return len(text), hashlib.md5(text.encode()).hexdigest()[:16]

out = []
with requests.Session() as sess:
    sess.headers.update({"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
    for i, r in enumerate(rows, 1):
        try:
            resp = sess.get(BASE + r["path"], timeout=30)
            blen, bhash = body_stats(resp.text)
        except Exception:
            blen, bhash = 0, ""
        rr = dict(r)
        rr["body_chars"] = blen
        rr["body_hash"] = bhash
        out.append(rr)
        if i % 200 == 0:
            print(i, flush=True)

with open("_audit_5cd66aa1_20261205_final2.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()), extrasaction="ignore")
    w.writeheader()
    w.writerows(out)

lens = [int(r["body_chars"]) for r in out]
print("\nbody chars: min", min(lens), "max", max(lens), "avg", round(sum(lens)/len(lens)))
print("<500:", sum(1 for x in lens if x < 500), "500-999:", sum(1 for x in lens if 500 <= x < 1000),
      "1000-1999:", sum(1 for x in lens if 1000 <= x < 2000), ">=2000:", sum(1 for x in lens if x >= 2000))
print("<1000:", sum(1 for x in lens if x < 1000))

hashes = Counter(r["body_hash"] for r in out if r["body_hash"])
dups = {h: n for h, n in hashes.items() if n > 1}
print("duplicate body groups:", len(dups), "pages involved:", sum(dups.values()))
for h, n in sorted(dups.items(), key=lambda kv: -kv[1])[:5]:
    print(n, [r["path"] for r in out if r["body_hash"] == h][:5])