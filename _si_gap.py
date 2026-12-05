import json, os, re, hashlib, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(path, timeout=20):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.read()
        except Exception:
            return e.code, b""

si = {p["slug"] for p in json.load(open("/tmp/si.json"))["pages"]}
home_md5 = hashlib.md5(get("/")[1]).hexdigest()

cands = set()
if os.path.exists("all_content_slugs.txt"):
    for line in open("all_content_slugs.txt", encoding="utf-8", errors="replace"):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        s = s.split()[0]
        s = s.rstrip("/")
        if s.startswith("http"):
            s = s.replace(BASE + "/", "")
        if s.endswith(".html"):
            s = s[:-5]
        if s and s != "index":
            cands.add(s)

print("candidates from all_content_slugs:", len(cands))
extra = sorted(cands - si)
print("not in SI:", len(extra), extra[:20])

def check(s):
    st, b = get("/" + s)
    return (s, st, len(b), hashlib.md5(b).hexdigest() == home_md5)

res = []
with ThreadPoolExecutor(max_workers=16) as ex:
    for r in ex.map(check, extra[:300]):
        res.append(r)
print("\nchecked:", len(res))
print("non-200:", [(r[0], r[1]) for r in res if r[1] != 200][:20])
print("homepage fallback:", sum(1 for r in res if r[3]))
real = [r for r in res if r[3] == False]
print("distinct content (potential live pages):", len(real), real[:10])