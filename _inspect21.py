import csv, os, requests, re, hashlib
from collections import Counter, defaultdict
from bs4 import BeautifulSoup

work = r"C:\Users\Nathans first comput\knox\_audit_work"
rows = list(csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8")))

titles = Counter(r["Title"] for r in rows if r["Title"])
dups = {t: c for t, c in titles.items() if c > 1}
print("duplicate title groups:", len(dups), "pages:", sum(dups.values()))
print("\nTop groups:")
for t, c in sorted(dups.items(), key=lambda x: -x[1])[:15]:
    slugs = [r["Page"] for r in rows if r["Title"] == t]
    print(f"{c:3d} | {t[:90]} | e.g. {slugs[:3]}")

metas = [r["Meta"] for r in rows if r["Meta"]]
print("\nnon-empty metas:", len(metas), "unique metas:", len(set(metas)))
mc = Counter(metas)
print("meta groups with duplicates:", sum(1 for c in mc.values() if c > 1), "pages in dup metas:", sum(c for c in mc.values() if c > 1))
print("top meta dup:", mc.most_common(3))

# body similarity sample for top title group
top_title = max(dups.items(), key=lambda x: x[1])[0]
slugs = [r["Page"] for r in rows if r["Title"] == top_title][:6]
print("\nTop group sample:", top_title[:80], "count", len(slugs))
BASE = "https://5cd66aa1.knox-demand.pages.dev"
def body(slug):
    try:
        r = requests.get(BASE + "/" + slug, timeout=25, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.text, "html.parser")
        for s in soup(["script", "style", "noscript"]):
            s.decompose()
        text = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
        return text
    except Exception as e:
        return ""
texts = [body(s) for s in slugs]
for s, t in zip(slugs, texts):
    print(s, "chars", len(t), "md5", hashlib.md5(t.encode()).hexdigest()[:10])
print("unique bodies:", len(set(texts)))