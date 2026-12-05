import csv, json, os, re, requests
from collections import Counter
from bs4 import BeautifulSoup
os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"

rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))
print("total", len(rows))
print("status counts", Counter(r["status"] for r in rows))
print("http", Counter(r["http"] for r in rows))
print("redirects", sum(1 for r in rows if r["redirected"] == "True"))
print("ld_valid", Counter(r["ld_valid"] for r in rows), "ld_bad", Counter(int(r["ld_bad"]) for r in rows))

# malformed meta tag check for missing ones
print("\nmissing meta detail:")
for r in rows:
    if not r["meta"]:
        p = BASE + r["path"]
        html = requests.get(p, timeout=20).text
        has_og = bool(re.search(r'<meta[^>]+property=["\']og:description["\']', html, re.I))
        broken = bool(re.search(r'(?<!<)name=["\']description["\']', html, re.I))
        print(f"{r['path']:<55} og={has_og} broken_tag={broken}")

# search page
print("\nsearch.html headings:")
html = requests.get(BASE + "/search.html", timeout=20).text
soup = BeautifulSoup(html, "html.parser")
print("h1:", [h.get_text()[:80] for h in soup.find_all("h1")])
print("h2 count:", len(soup.find_all("h2")))
print("meta:", (soup.find("meta", attrs={"name": "description"}) or {}).get("content") if soup.find("meta", attrs={"name": "description"}) else None)

# homepage schema urls
print("\nhomepage schema:")
html = requests.get(BASE + "/", timeout=20).text
soup = BeautifulSoup(html, "html.parser")
for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
    print(s.get_text()[:400])

# 404 behavior
for p in ["/asdfqwer-xyz.html", "/about.html", "/browse.html", "/glossary.html", "/privacy.html", "/terms.html", "/sitemap.xml", "/robots.txt"]:
    rr = requests.get(BASE + p, timeout=20, allow_redirects=True)
    print(p, rr.status_code, len(rr.content), "homepage-title" if "Every Homeowner Question" in rr.text[:2000] else "other")
