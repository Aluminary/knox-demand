import requests, re, json, os
from bs4 import BeautifulSoup
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
BASE="https://5cd66aa1.knox-demand.pages.dev"

def get(path):
    r=requests.get(BASE+path, timeout=30, headers=UA)
    return r.status_code, r.text

# local files for missing pages
local_dir="content"
for f in ["about.html","browse.html","glossary.html","privacy.html","search.html","page08-electrical.html","page500-story-home-journey.html","page501-story-home-fixes-planting.html"]:
    p=os.path.join(local_dir,f)
    if os.path.exists(p):
        t=open(p,encoding="utf-8",errors="replace").read()
        soup=BeautifulSoup(t,"html.parser")
        title=soup.title.get_text().strip() if soup.title else ""
        h1s=[re.sub(r"\s+"," ",h.get_text(" ",strip=True)) for h in soup.find_all("h1")]
        print(f"{f:48} title={title[:90]!r} h1={h1s[:1]} len={len(t)}")
    else:
        print(f"{f:48} FILE MISSING")

print("\n--- live titles for missing pages ---")
for f in ["about.html","browse.html","glossary.html","privacy.html","search.html","page08-electrical.html","page500-story-home-journey.html","page501-story-home-fixes-planting.html"]:
    st,t=get("/"+f)
    soup=BeautifulSoup(t,"html.parser")
    print(f"{f:48} HTTP {st} len={len(t):5} title={soup.title.get_text().strip()[:80]!r}")

print("\n--- search index sample entries ---")
st,idx=get("/search-index.json")
data=json.loads(idx)
pages=data.get("pages",data) if isinstance(data,dict) else data
print("count",len(pages),"keys",list(pages[0].keys()))
for s in ["index.html","page01-afford.html","page19-bed-bug-bites.html","page20-toddler-bed.html","about.html","page08-electrical.html"]:
    for p in pages:
        if p.get("slug")==s:
            print(s,"=>",json.dumps(p)[:400])
            break
    else:
        print(s,"=> NOT IN SI")

print("\n--- sitemap ---")
st,x=get("/sitemap.xml")
print("status",st,"len",len(x),"loc count",x.count("<loc>"))
print(x[:500])
