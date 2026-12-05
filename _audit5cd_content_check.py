import csv, os, re
from bs4 import BeautifulSoup

os.chdir(r"C:/Users/Nathans first comput/knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh.csv", encoding="utf-8-sig")))
missing = [r for r in rows if not r["meta"]]
print("live pages missing meta:", len(missing))
for r in missing:
    f = "content/" + r["path"].strip("/") + ".html"
    if not os.path.exists(f):
        f = "content/" + r["path"].strip("/")
    if not os.path.exists(f):
        print(r["path"], "content file missing")
        continue
    h = open(f, encoding="utf-8", errors="replace").read()
    s = BeautifulSoup(h, "html.parser")
    m = s.find("meta", attrs={"name": re.compile("^description$", re.I)})
    meta = (m.get("content") or "").strip() if m else ""
    print(f"{r['path']:<35} live={r['meta_len']:>3} content={len(meta):>3} | {meta[:70]}")

print("\n=== undeployed content pages ===")
for slug in ["about.html", "browse.html", "glossary.html", "page08-electrical.html",
             "page500-story-home-journey.html", "page501-story-home-fixes-planting.html", "search.html"]:
    f = "content/" + slug
    if not os.path.exists(f):
        print(slug, "NO CONTENT FILE")
        continue
    h = open(f, encoding="utf-8", errors="replace").read()
    s = BeautifulSoup(h, "html.parser")
    m = s.find("meta", attrs={"name": re.compile("^description$", re.I)})
    meta = (m.get("content") or "").strip() if m else ""
    t = s.title.get_text(strip=True) if s.title else ""
    h1 = [x.get_text(" ", strip=True) for x in s.find_all("h1")]
    print(f"{slug:<45} title={len(t):>3} meta={len(meta):>3} h1={len(h1)} | {t[:70]}")
