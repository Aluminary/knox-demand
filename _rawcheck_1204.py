import json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0 Safari/537.36"

r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
slugs = [x["slug"] for x in r]
stale_pats = ["https://https://", "3cae537a", "49ac77ed", "a2d8cfc8", "e70725fe", "e139562f", "6a017ec2", "5cd66aa1"]

def check(slug):
    url = BASE + "/" + slug
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            body = resp.read().decode("utf-8", "replace")
    except Exception as e:
        return slug, None, str(e)
    hits = [p for p in stale_pats if p in body]
    canon = re.search(r'<link rel="canonical" href="([^"]*)"', body)
    ogurl = re.search(r'<meta property="og:url" content="([^"]*)"', body)
    return slug, len(body), {"hits": hits, "canonical": canon.group(1) if canon else None, "og:url": ogurl.group(1) if ogurl else None}

res = {}
with ThreadPoolExecutor(max_workers=16) as ex:
    futs = {ex.submit(check, s): s for s in slugs}
    for f in as_completed(futs):
        res[f.result()[0]] = f.result()[2]

print("checked:", len(res))
hit_pages = [(s, v.get("hits")) for s, v in res.items() if v and v.get("hits")]
print("pages with stale/doubled URL strings:", len(hit_pages))
for s, h in hit_pages[:40]:
    print(" ", s, h)

canon_missing = [s for s, v in res.items() if v and not v.get("canonical")]
og_missing = [s for s, v in res.items() if v and not v.get("og:url")]
print("\nno canonical:", len(canon_missing), canon_missing[:10])
print("no og:url:", len(og_missing), og_missing[:10])

# canonical correctness vs slug
bad_canon = []
for s, v in res.items():
    c = v.get("canonical") if v else None
    if c and ("5cd66aa1" not in c) and ("knox-demand.pages.dev" in c):
        bad_canon.append((s, c))
print("\ncanonical points to other deploy:", len(bad_canon))
for s, c in bad_canon[:20]:
    print(" ", s, "->", c)