import csv, json, os, re, urllib.request
from bs4 import BeautifulSoup
from collections import Counter

ROOT = r"C:/Users/Nathans first comput/knox"
os.chdir(ROOT)
BASE = "https://5cd66aa1.knox-demand.pages.dev"

def fetch(u):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", "replace")

def summary(html):
    s = BeautifulSoup(html, "html.parser")
    title = s.title.get_text(strip=True) if s.title else ""
    m = s.find("meta", attrs={"name": re.compile("^description$", re.I)})
    meta = (m.get("content") or "").strip() if m else ""
    h1s = [h.get_text(" ", strip=True) for h in s.find_all("h1")]
    return title, meta, h1s

print("=== live page01 ===")
st, html = fetch(BASE + "/page01-afford")
t, m, h1 = summary(html)
print("http", st, "title", t[:90])
print("meta", repr(m[:120]), "len", len(m))
print("h1", h1)

print("\n=== live search.html ===")
st, html = fetch(BASE + "/search.html")
t, m, h1 = summary(html)
print("http", st, "title", t[:90], "meta len", len(m), "h1", h1[:3])

print("\n=== CSV summary ===")
rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))
print("rows", len(rows))
print("http", Counter(r["http"] for r in rows))
print("status top", Counter(r["status"] for r in rows).most_common(10))
bad = [r for r in rows if r["status"] != "OK"]
print("non-OK", len(bad))
for r in bad[:25]:
    print(" ", r["path"], r["http"], "|", r["status"][:80])

print("\n=== search-index vs CSV ===")
si = json.load(open("search-index.json", encoding="utf-8-sig"))
slugs = {p["slug"] for p in si}
print("si pages", len(si), "unique", len(slugs))
csvpaths = {r["path"] for r in rows}
print("si not in csv", sorted(slugs - csvpaths)[:20])
print("csv not in si", sorted(csvpaths - slugs)[:20])
