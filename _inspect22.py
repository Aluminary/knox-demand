import csv, os, re, requests, statistics
from collections import Counter, defaultdict
from bs4 import BeautifulSoup

work = r"C:\Users\Nathans first comput\knox\_audit_work"
rows = list(csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8")))
titles = Counter(r["Title"] for r in rows if r["Title"])
dups = {t: c for t, c in titles.items() if c > 1}
top_title = max(dups.items(), key=lambda x: x[1])[0]
slugs = [r["Page"] for r in rows if r["Title"] == top_title]
print("group size", len(slugs), "title", top_title)

BASE = "https://5cd66aa1.knox-demand.pages.dev"
def body_len(slug):
    try:
        r = requests.get(BASE + "/" + slug, timeout=25, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.text, "html.parser")
        for s in soup(["script", "style", "noscript"]):
            s.decompose()
        # main content only if present
        main = soup.find("main") or soup.body
        text = re.sub(r"\s+", " ", main.get_text(" ", strip=True))
        return len(text)
    except Exception:
        return -1

lens = [body_len(s) for s in slugs]
print("fetched", len(lens), "min", min(lens), "median", statistics.median(lens), "max", max(lens))
print("under 1500 chars:", sum(1 for x in lens if 0 <= x < 1500), "of", len(lens))
print("sample lens:", lens[:10])

# print one page's main text
r = requests.get(BASE + "/" + slugs[0], timeout=25, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(r.text, "html.parser")
for s in soup(["script", "style", "noscript"]):
    s.decompose()
main = soup.find("main") or soup.body
print("\n=== TEXT SAMPLE", slugs[0], "===")
print(re.sub(r"\s+", " ", main.get_text(" ", strip=True))[:1500])