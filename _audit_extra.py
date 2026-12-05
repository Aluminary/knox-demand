import os, re, json, glob, hashlib, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(path, timeout=25):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.geturl(), e.read()
        except Exception:
            return e.code, e.geturl(), b""

si = json.load(open("/tmp/si.json"))["pages"]
si_slugs = {p["slug"] for p in si}
norm = lambda s: s[:-5] if s.endswith(".html") else s
si_norm = {norm(s) for s in si_slugs}

repo = {os.path.basename(f)[:-5] for f in glob.glob("page*.html")}
print("repo page files:", len(repo))
print("SI normalized:", len(si_norm))
print("repo not in SI:", len(repo - si_norm))
print("SI not in repo:", len(si_norm - repo))
print("sample repo only:", sorted(repo - si_norm)[:15])
print("sample SI only:", sorted(si_norm - repo)[:15])

# homepage hash
s, f, home = get("/")
home_md5 = hashlib.md5(home).hexdigest()
print("\nhomepage:", s, len(home), home_md5, f)

def check(slug):
    url = BASE + "/" + slug
    try:
        st, fin, body = get("/" + slug)
    except Exception as e:
        return (slug, "ERR", str(e), 0, "")
    return (slug, st, fin.replace(BASE, ""), len(body), hashlib.md5(body).hexdigest())

only = sorted(repo - si_norm)
print("\ntesting repo-only slugs:", len(only))
res = []
with ThreadPoolExecutor(max_workers=16) as ex:
    for r in ex.map(check, only):
        res.append(r)

from collections import Counter
print("status:", Counter(r[1] for r in res))
fb = [r for r in res if r[4] == home_md5]
print("homepage fallback:", len(fb), [r[0] for r in fb[:20]])
print("non-200:", [r[:2] for r in res if r[1] != 200][:20])
json.dump([{"slug": r[0], "status": r[1], "final": r[2], "bytes": r[3], "md5": r[4]} for r in res], open("_audit_repo_only.json", "w"), indent=1)