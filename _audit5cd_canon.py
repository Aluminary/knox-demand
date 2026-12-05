import csv, json, os, re, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
os.chdir(r"C:/Users/Nathans first comput/knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh.csv", encoding="utf-8-sig")))
paths = [r["path"] for r in rows]

def check(p):
    url = BASE + (p if p != "/" else "/")
    try:
        r = requests.get(url, timeout=30, allow_redirects=True,
                         headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
        s = BeautifulSoup(r.text, "html.parser")
        cans = s.find_all("link", attrs={"rel": re.compile("^canonical$", re.I)})
        descs = s.find_all("meta", attrs={"name": re.compile("^description$", re.I)})
        ogtypes = s.find_all("meta", attrs={"property": re.compile("^og:type$", re.I)})
        robots = s.find_all("meta", attrs={"name": re.compile("^robots$", re.I)})
        return {
            "path": p,
            "canon": len(cans),
            "canon_href": cans[0].get("href") if cans else "",
            "desc_count": len(descs),
            "ogtype_count": len(ogtypes),
            "robots": [ (x.get("content") or "") for x in robots ],
            "xrobots": r.headers.get("x-robots-tag", ""),
        }
    except Exception as e:
        return {"path": p, "canon": -1, "canon_href": "", "desc_count": -1, "ogtype_count": -1, "robots": [], "xrobots": f"ERR {e}"}

with ThreadPoolExecutor(max_workers=32) as ex:
    res = list(ex.map(check, paths))

print("pages", len(res))
print("canonical count", {n: sum(1 for r in res if r["canon"] == n) for n in sorted({r["canon"] for r in res})})
print("meta description count", {n: sum(1 for r in res if r["desc_count"] == n) for n in sorted({r["desc_count"] for r in res})})
print("og:type count", {n: sum(1 for r in res if r["ogtype_count"] == n) for n in sorted({r["ogtype_count"] for r in res})})
print("robots meta values", {tuple(r["robots"]) for r in res})
print("x-robots-tag values", {r["xrobots"] for r in res})
print("\npages with canonical:")
for r in res:
    if r["canon"]:
        print(r["path"], r["canon"], r["canon_href"])
print("\npages with duplicate description meta:")
for r in res:
    if r["desc_count"] > 1:
        print(r["path"], r["desc_count"])
