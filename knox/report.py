import json, re, urllib.request, urllib.error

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

# Known actual content pages (those rendered server-side with real content)
pages = ["index.html",
         "page01-afford.html", "page02-preapproval.html", "page03-leaky-faucet.html",
         "page04-hvac-filter.html", "page05-unclog-sink.html"]

print("SEARCH_INDEX_SLUGS:", len(indexed))
print("ACTUAL_CONTENT_PAGES:", len(pages))

print("\n=== REPORT: Page | HTTP | Title | H1 | Meta | Schema | Status ===")
print("Page | HTTP | Title | H1 | Meta | Schema | Status")
for slug in pages:
    st, body = fetch(BASE + "/" + slug)
    title = re.search(r'<title>(.*?)</title>', body, re.S)
    desc = re.search(r'<meta name="description" content="(.*?)"', body, re.S)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    schema = re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S)
    t = title.group(1).strip().replace("\n", " ") if title else "NONE"
    d = desc.group(1).strip().replace("\n", " ") if desc else "MISSING"
    h = h1.group(1).strip().replace("\n", " ").replace("<br/>", " ") if h1 else "NONE"
    s = "YES" if schema else "NO"
    ok = (st == 200 and t != "NONE" and d != "MISSING" and h != "NONE" and s == "YES")
    status = "OK" if ok else "ISSUE"
    print("%-26s %-6s %-45s %-40s %-40s %-6s %s" % (slug, st, t[:43], h[:38], d[:38], s, status))

# Meta description word count sanity
print("\n=== META DESCRIPTION WORD COUNTS (content pages) ===")
for slug in pages:
    st, body = fetch(BASE + "/" + slug)
    desc = re.search(r'<meta name="description" content="(.*?)"', body, re.S)
    if desc:
        words = len(desc.group(1).split())
        print("%-26s %d words" % (slug, words))
    else:
        print("%-26s MISSING" % slug)

# HTTP check all index slugs
print("\n=== HTTP CHECK ALL %d INDEX SLUGS ===" % len(indexed))
fails = []
with __import__("concurrent.futures").ThreadPoolExecutor(max_workers=20) as ex:
    futs = {ex.submit(fetch, BASE + "/" + s): s for s in indexed}
    for f in __import__("concurrent.futures").as_completed(futs):
        if f.result()[0] != 200:
            fails.append((futs[f], f.result()[0]))
print("NON-200:", len(fails))
for s, st in fails:
    print("   ", s, st)

# JSON-LD domain mismatch check
print("\n=== JSON-LD DOMAIN CHECK (homepage) ===")
st, body = fetch(BASE + "/index.html")
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', body, re.S)
for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S):
    if "Organization" in block or "Article" in block:
        print(block[:400].replace("\n", " "))
