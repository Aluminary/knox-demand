import csv, os, re, json
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
work = r"C:\Users\Nathans first comput\knox\_audit_work"
rows = list(csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8")))
slugs = [r["Page"] for r in rows]

def measure(slug):
    try:
        r = requests.get(BASE + "/" + slug, timeout=25,
                         headers={"User-Agent": "Mozilla/5.0"}, allow_redirects=True)
        soup = BeautifulSoup(r.text, "html.parser")
        for s in soup(["script", "style", "noscript"]):
            s.decompose()
        main = soup.find("main") or soup.body or soup
        text = re.sub(r"\s+", " ", main.get_text(" ", strip=True))
        words = len(text.split())
        return {"Page": slug, "HTTP": r.status_code, "BodyChars": len(text), "Words": words}
    except Exception as e:
        return {"Page": slug, "HTTP": "ERR", "BodyChars": 0, "Words": 0, "Error": str(e)[:80]}

out = []
with ThreadPoolExecutor(max_workers=20) as ex:
    futs = {ex.submit(measure, s): s for s in slugs}
    for i, f in enumerate(as_completed(futs), 1):
        out.append(f.result())
        if i % 100 == 0:
            print("done", i, flush=True)

out.sort(key=lambda x: x["Page"])
with open(os.path.join(work, "body_lengths.csv"), "w", newline="", encoding="utf-8") as fh:
    import csv as _csv
    w = _csv.DictWriter(fh, fieldnames=["Page", "HTTP", "BodyChars", "Words", "Error"])
    w.writeheader()
    w.writerows(out)

lens = [x["BodyChars"] for x in out if isinstance(x["BodyChars"], int)]
print("\nmeasured", len(lens))
print("min", min(lens), "median", sorted(lens)[len(lens)//2], "max", max(lens))
for cutoff in [500, 800, 1000, 1500, 2000, 3000]:
    print(f"under {cutoff} chars:", sum(1 for x in lens if x < cutoff))
print("under 1500 total:", sum(1 for x in lens if x < 1500))