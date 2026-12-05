import csv, os, re, urllib.request
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
os.chdir(r"C:/Users/Nathans first comput/knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh.csv", encoding="utf-8-sig")))

def probe(path):
    url = BASE + (path if path != "/" else "/")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    r = urllib.request.urlopen(req, timeout=30)
    s = BeautifulSoup(r.read().decode("utf-8", "replace"), "html.parser")
    og = s.find("meta", attrs={"property": "og:description"})
    rob = s.find("meta", attrs={"name": "robots"})
    return (og.get("content") if og else None), (rob.get("content") if rob else None)

print("15 pages missing meta description:")
for r in rows:
    if not r["meta"]:
        og, rob = probe(r["path"])
        print(f"{r['path']:<35} og_desc={bool(og)} robots_meta={rob!r} schema={r['schema']}")

print("\npages without robots meta:")
for r in rows:
    og, rob = probe(r["path"])
    if rob is None:
        print(r["path"], r["title"][:60])
