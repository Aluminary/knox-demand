import csv, json, re, hashlib
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from bs4 import BeautifulSoup
import requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
idx = json.load(open("_live_si.json", encoding="utf-8"))["pages"]
slugs = [p["slug"] for p in idx]

def get(s):
    try:
        r = requests.get(BASE + "/" + s, timeout=25, allow_redirects=True,
                         headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.text, "html.parser")
        text = soup.get_text(" ", strip=True)
        words = len(text.split())
        body = re.sub(r"\s+", " ", text.lower())
        return {"slug": s, "words": words, "hash": hashlib.md5(body.encode()).hexdigest()[:16],
                "h1": (soup.find("h1").get_text(" ", strip=True) if soup.find("h1") else "")}
    except Exception as e:
        return {"slug": s, "words": -1, "hash": "", "h1": "", "err": str(e)[:80]}

out = []
with ThreadPoolExecutor(max_workers=24) as ex:
    futs = {ex.submit(get, s): s for s in slugs}
    for f in as_completed(futs):
        out.append(f.result())

with open("_audit_work/wordcounts.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["slug", "words", "hash", "h1", "err"])
    w.writeheader(); w.writerows(out)

words = [o["words"] for o in out if o["words"] >= 0]
print("pages:", len(out), "errors:", sum(1 for o in out if o["words"] < 0))
print("word min/avg/median/max:", min(words), round(sum(words)/len(words),1), sorted(words)[len(words)//2], max(words))
print("under 300 words:", sum(1 for x in words if x < 300))
print("under 500 words:", sum(1 for x in words if x < 500))
print("under 1000 words:", sum(1 for x in words if x < 1000))
print("exact duplicate bodies:", len(out) - len({o["hash"] for o in out if o["hash"]}))
print("\ntop duplicate body groups:")
hc = Counter(o["hash"] for o in out if o["hash"])
for h, c in hc.most_common(10):
    if c > 1:
        ex = [o["slug"] for o in out if o["hash"] == h][:3]
        print(f"  {c:3d}  {ex}")
