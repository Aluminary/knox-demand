import json, hashlib, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
BASE = "https://5cd66aa1.knox-demand.pages.dev"
ex = json.load(open("_audit_run3/results_extra.json"))
copies = [r["slug"] for r in ex if r["size"] == 7159]

def get(slug):
    try:
        req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0 audit"})
        b = urllib.request.urlopen(req, timeout=20).read()
        return slug, len(b), hashlib.md5(b).hexdigest()
    except Exception as e:
        return slug, 0, "ERR:" + str(e)[:40]

out = []
with ThreadPoolExecutor(max_workers=16) as e:
    futs = {e.submit(get, s): s for s in copies}
    for f in as_completed(futs):
        out.append(f.result())

idx_hash = "456ab01a24aeefa9f62c957c662dbdfb"
same = [r for r in out if r[2] == idx_hash]
print("copies checked:", len(out), "byte-identical to index:", len(same))
print("non-identical:", [r for r in out if r[2] != idx_hash][:10])
print("non-200/errors:", [r for r in out if r[1] == 0][:10])
json.dump(out, open("_audit_run3/soft404_hash.json", "w"), indent=1)