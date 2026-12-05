import urllib.request, urllib.error, hashlib, json
from concurrent.futures import ThreadPoolExecutor

HOST = "https://5cd66aa1.knox-demand.pages.dev"
pages = json.load(open("_audit_run/si.json", encoding="utf-8"))["pages"]

def get(path):
    url = HOST + path
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read()
            return r.status, hashlib.md5(b).hexdigest(), len(b)
    except urllib.error.HTTPError as e:
        return e.code, "", 0
    except Exception as e:
        return -1, "", 0

st, hm, hl = get("/")
print("homepage:", st, hm, hl)

def job(p):
    s = p["slug"]
    path = "/" if s in ("index.html", "") else "/" + s
    a = get(path)
    return s, a[0], a[1], a[2]

out = []
with ThreadPoolExecutor(max_workers=16) as ex:
    for i, r in enumerate(ex.map(job, pages), 1):
        out.append(r)
        if i % 150 == 0:
            print(" ", i, flush=True)

json.dump(out, open("_audit_run/bodies.json", "w"))
print("\nmatched homepage body:", sum(1 for s, st, md, n in out if md == hm))
print("size == 7188:", sum(1 for s, st, md, n in out if n == 7188))
print("status != 200:", sum(1 for s, st, md, n in out if st != 200))
print("size distribution sample:", sorted(set(n for s, st, md, n in out))[:10])