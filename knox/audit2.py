import json, re, urllib.request, urllib.error, concurrent.futures

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return None, str(e)

with open("search-index.json") as f:
    idx = json.load(f)["pages"]
indexed = [p.get("slug") for p in idx]
print("INDEXED_SLUGS_COUNT:", len(indexed))

# Audit the 6 known pages
print("\n=== AUDIT TABLE (6 known pages) ===")
print("%-28s %-6s %-60s %-45s %-40s %-6s %s" % ("Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status"))
for slug in ["index.html", "page01-afford.html", "page02-preapproval.html", "page03-leaky-faucet.html", "page04-hvac-filter.html", "page05-unclog-sink.html"]:
    st, body = fetch(BASE + "/" + slug)
    title = re.search(r'<title>(.*?)</title>', body, re.S)
    desc = re.search(r'<meta name="description" content="(.*?)"', body, re.S)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    schema = re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S)
    t = title.group(1).strip() if title else "NONE"
    d = desc.group(1).strip() if desc else "NONE"
    h = h1.group(1).strip() if h1 else "NONE"
    s = len(schema) > 0
    status = "OK" if st == 200 else "FAIL"
    print("%-28s %-6s %-60s %-45s %-40s %-6s %s" % (slug, st, t[:58], h[:43], d[:38], s, status))

# Check HTTP status of ALL index slugs
print("\n=== HTTP CHECK ALL %d INDEX SLUGS ===" % len(indexed))
fails = []
with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
    futs = {ex.submit(fetch, BASE + "/" + s): s for s in indexed}
    for i, f in enumerate(futures_ := futs):
        pass
    for f in concurrent.futures.as_completed(futs):
        slug = futs[f]
        st, _ = f.result()
        if st != 200:
            fails.append((slug, st))
print("NON-200 COUNT:", len(fails))
for slug, st in fails:
    print("   ", slug, st)
