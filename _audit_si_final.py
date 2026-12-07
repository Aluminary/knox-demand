import requests, json, hashlib, os
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
BASE="https://5cd66aa1.knox-demand.pages.dev"

def get(p):
    r=requests.get(BASE+p, timeout=30, headers=UA)
    return r.status_code, r.text

st,t=get("/search-index.json")
local=open("search-index.json",encoding="utf-8").read()
print("deployed SI bytes",len(t),"md5",hashlib.md5(t.encode()).hexdigest())
print("local SI bytes",len(local),"md5",hashlib.md5(local.encode()).hexdigest())
print("identical", t==local)

data=json.loads(t)
pages=data.get("pages",data) if isinstance(data,dict) else data
print("SI entries",len(pages))
for s in ["page19-bed-bug-bites.html","page19-garden-bed.html","page20-toddler-bed.html"]:
    for p in pages:
        if p["slug"]==s:
            print("\nSI",s,"=>",repr(p["title"]))
            break

print("\nrobots.txt:")
st,t=get("/robots.txt")
print(st, t[:500])
print("\nsitemap.xml first 300:")
st,t=get("/sitemap.xml")
print(st, t[:300])
