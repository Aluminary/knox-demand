import json, urllib.request, urllib.error, concurrent.futures, sys

BASE = "https://5cd66aa1.knox-demand.pages.dev"
INDEX = sys.argv[1] if len(sys.argv) > 1 else "knoxdemand/search-index.json"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read(200).decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return None, str(e)

with open(INDEX) as f:
    idx = json.load(f)["pages"]
slugs = [p.get("slug") for p in idx]
print("TOTAL_SLUGS:", len(slugs))

fails = []
with concurrent.futures.ThreadPoolExecutor(max_workers=30) as ex:
    futs = {ex.submit(fetch, BASE + "/" + s): s for s in slugs}
    for f in concurrent.futures.as_completed(futs):
        slug = futs[f]
        st, body = f.result()
        if st != 200:
            fails.append((slug, st))

print("NON_200_COUNT:", len(fails))
for s, st in fails:
    print("   ", s, st)
