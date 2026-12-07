import csv, os, re, requests
from concurrent.futures import ThreadPoolExecutor, as_completed
BASE="https://5cd66aa1.knox-demand.pages.dev"
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
rows=list(csv.DictReader(open("_audit_5cd66aa1_20261206_full.csv",encoding="utf-8-sig")))

def check(path):
    try:
        r=requests.get(BASE+path,timeout=30,headers=UA)
        t=r.text
        cans=re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>',t,re.I)
        good=sum(1 for c in cans if re.search(r'rel=["\']canonical["\']',c,re.I))
        bad=sum(1 for c in cans if "https://https://" in c or "pages.dev.pages.dev" in c)
        return path, len(cans), bad
    except Exception as e:
        return path, -1, -1

with ThreadPoolExecutor(max_workers=32) as ex:
    res=list(ex.map(check,[r["path"] for r in rows]))
print("pages",len(res))
print("no canonical:",sum(1 for p,n,b in res if n==0))
print("has canonical:",sum(1 for p,n,b in res if n>0))
print("canonical with bad host:",sum(1 for p,n,b in res if b>0))
print("samples with canonical:",[ (p,n,b) for p,n,b in res if n>0][:5])
