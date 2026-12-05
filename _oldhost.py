import json, re, urllib.request, urllib.error, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.read()
    except Exception as e:
        return None, str(e), b""

print("=== old deployment 5c8052c7 ===")
for p in ["/", "/page01-afford"]:
    s, f, b = get("https://5c8052c7.knox-demand.pages.dev" + p)
    print(p, s, f, len(b), b[:80])

print("\n=== hardcoded old host in live pages ===")
res = json.load(open("_audit_seo2_full.json"))
old = 0
examples = []
for r in res:
    if "5c8052c7" in r.get("final", "") or True:
        pass
# re-fetch a sample and count old host in body
import random
sample = [r["slug"] for r in res[:120]]
cnt = 0
for s in sample:
    st, f, b = get(BASE + "/" + s)
    t = b.decode("utf-8", "replace")
    if "5c8052c7" in t:
        cnt += 1
        if len(examples) < 5:
            examples.append(s)
print(f"pages containing 5c8052c7: {cnt}/{len(sample)}", examples)

print("\n=== current host in nav? ===")
st, f, b = get(BASE + "/page01-afford")
t = b.decode("utf-8", "replace")
print("5cd66aa1 in body:", "5cd66aa1" in t, "| 5c8052c7 in body:", "5c8052c7" in t)