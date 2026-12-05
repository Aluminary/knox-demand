import os, re, json, urllib.request, concurrent.futures
BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

req=urllib.request.Request(BASE+"/search-index.json", headers={"User-Agent":UA})
idx=json.load(urllib.request.urlopen(req, timeout=60))["pages"]
slugs=[p["slug"] for p in idx]

def fetch(slug):
    try:
        r=urllib.request.urlopen(urllib.request.Request(BASE+"/"+slug, headers={"User-Agent":UA}), timeout=25)
        return slug, r.read().decode("utf-8","replace")
    except Exception as e:
        return slug, ""

def scan(html):
    blocks=re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S|re.I)
    bugs=[]; valid=0; bad=0; types=[]
    for b in blocks:
        if "https://https://" in b or ".knox-demand.pages.dev.knox-demand.pages.dev" in b:
            m=re.search(r'"(?:url|@id|mainEntityOfPage)"\s*:\s*"([^"]+)"', b)
            bugs.append(m.group(1) if m else b[:120])
        try:
            j=json.loads(b); valid+=1
            if isinstance(j,dict): types.append(j.get("@type"))
        except Exception: bad+=1
    return len(blocks), valid, bad, bugs, types

res=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    for slug,html in ex.map(fetch, slugs):
        n,ok,bad,bugs,types=scan(html)
        res.append((slug,n,ok,bad,bugs,types))

print("pages:", len(res))
print("ld block counts:", {n: sum(1 for r in res if r[1]==n) for n in sorted({r[1] for r in res})})
print("invalid json:", sum(r[3] for r in res))
print("pages with URL bug:", sum(1 for r in res if r[4]))
for r in res:
    if r[4]:
        print("BUG", r[0], r[4][:2])
print("types:", {t: sum(1 for r in res if t in r[5]) for t in ["Article","FAQPage","Organization","WebPage","BreadcrumbList","LocalBusiness"]})