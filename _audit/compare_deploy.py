import hashlib, json, os, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
HOSTS = [BASE, "https://knox-demand.pages.dev", "https://a2d8cfc8.knox-demand.pages.dev", "https://e70725fe.knox-demand.pages.dev"]
LOCAL_DIR = "content"
PATHS = ["index.html", "about.html", "browse.html", "contact.html", "page01-afford.html", "page02-preapproval.html", "page19-bed-bug-bites.html", "page21-mattress.html"]

def fetch(host, path):
    url = host + "/" + path
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read()
            return url, r.status, len(b), hashlib.md5(b).hexdigest(), r.headers.get("content-type", ""), r.headers.get("x-robots-tag", "")
    except urllib.error.HTTPError as e:
        return url, e.code, 0, "", "", ""
    except Exception as e:
        return url, "ERR", 0, "", "", repr(e)[:80]

def local(path):
    p = os.path.join(LOCAL_DIR, path)
    if not os.path.exists(p):
        return None
    b = open(p, "rb").read()
    return len(b), hashlib.md5(b).hexdigest()

items = [(h, p) for h in HOSTS for p in PATHS]
with ThreadPoolExecutor(max_workers=12) as ex:
    results = list(ex.map(lambda x: fetch(*x), items))

by_host = {}
for url, status, size, md5, ct, xrobots in results:
    host = url.split("/")[2].replace("pages.dev", "pages.dev")
    path = url.split("pages.dev/")[-1]
    by_host.setdefault(host, {})[path] = (status, size, md5, ct, xrobots)

for host in HOSTS:
    key = host.split("/")[2]
    print("\n==", host)
    for p in PATHS:
        s = by_host.get(key, {}).get(p, ("-", 0, "", "", ""))
        loc = local(p)
        same = "SAME" if loc and s[2] == loc[1] else ("local-only?" if loc and not s[2] else ("served-only" if not loc and s[2] else "DIFF"))
        print(f"{p:38} http={s[0]:<4} bytes={s[1]:<6} {same:<12} local={loc[0] if loc else '-':<6} md5={s[2][:8]} xrobots={s[4]!r}")
