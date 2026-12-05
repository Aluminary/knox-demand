import os, json, hashlib, urllib.request, concurrent.futures
BASE="https://5cd66aa1.knox-demand.pages.dev"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

def sha(b): return hashlib.sha256(b).hexdigest()

def live(slug):
    try:
        r=urllib.request.urlopen(urllib.request.Request(BASE+"/"+slug, headers={"User-Agent":UA}), timeout=25)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception:
        return None, b""

req=urllib.request.Request(BASE+"/search-index.json", headers={"User-Agent":UA})
slugs=[p["slug"] for p in json.load(urllib.request.urlopen(req, timeout=60))["pages"]]

def check(slug):
    local_path=slug
    if not os.path.exists(local_path):
        return slug, None, None, "missing local"
    local=open(local_path,"rb").read()
    status,body=live(slug)
    if not body:
        return slug, len(local), None, "no live body"
    return slug, len(local), len(body), "SAME" if sha(local)==sha(body) else "DIFF"

with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    res=list(ex.map(check, slugs))
from collections import Counter
print(Counter(r[3] for r in res))
print("local missing:", [r[0] for r in res if r[3]=="missing local"][:10])
print("no live body:", [r[0] for r in res if r[3]=="no live body"][:10])
diffs=[r for r in res if r[3]=="DIFF"]
print("diff count:", len(diffs))
for r in diffs[:30]: print(r)
print("same count:", sum(1 for r in res if r[3]=="SAME"))