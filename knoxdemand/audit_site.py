import json, re, urllib.request, urllib.error, concurrent.futures, sys
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
INDEX = sys.argv[1] if len(sys.argv) > 1 else "knoxdemand/search-index.json"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return None, str(e)

# Load index
with open(INDEX) as f:
    idx = json.load(f)["pages"]
indexed_slugs = [p.get("slug") for p in idx]
print("SEARCH_INDEX_SLUG_COUNT:", len(indexed_slugs))

# Cross-check: index slugs vs all_slugs.txt
try:
    all_slugs = [l.strip() for l in open("/c/Users/Nathans first comput/knox/all_slugs.txt") if l.strip()]
    print("ALL_SLUGS_TXT_COUNT:", len(all_slugs))
    idx_as_txt = set(s.rstrip(".html") for s in indexed_slugs)
    extra = [s for s in all_slugs if s not in idx_as_txt]
    missing = [s for s in idx_as_txt if s not in set(all_slugs)]
    print("SLUGS_IN_TXT_NOT_IN_INDEX:", len(extra), extra[:10])
    print("SLUGS_IN_INDEX_NOT_IN_TXT:", len(missing), missing[:10])
except Exception as e:
    print("all_slugs.txt read error:", e)

# Discover pages: internal links from homepage
st, html = fetch(BASE + "/index.html")
print("homepage HTTP:", st)
links = set(re.findall(r'href="([^"]+)"', html))
page_links = sorted({l for l in links if not l.startswith(("#", "http", "?", "/")) and l.endswith(".html")})
print("DISCOVERED_PAGES:", len(page_links))

# Audit each discovered page
print("\n=== AUDIT TABLE ===")
print("%-30s %-6s %-55s %-40s %-30s %-6s %s" % ("Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status"))
results = []
for slug in page_links:
    st, body = fetch(BASE + "/" + slug)
    title = re.search(r'<title>(.*?)</title>', body, re.S)
    desc = re.search(r'<meta name="description" content="(.*?)"', body, re.S)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    schema = re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S)
    t = title.group(1).strip() if title else ""
    d = desc.group(1).strip() if desc else ""
    h = h1.group(1).strip() if h1 else ""
    s = len(schema) > 0
    status = "OK" if st == 200 else "FAIL"
    results.append((slug, st, t, h, d, s, status))
    print("%-30s %-6s %-55s %-40s %-30s %-6s %s" % (slug, st, t[:53], h[:38], d[:28], s, status))

# Cross-check: slugs in index but not fetched
shortfall = [s for s in indexed_slugs if s not in set(page_links)]
print("\n=== INDEX SLUGS NOT IN DISCOVERED LINKS: %d ===" % len(shortfall))
for s in shortfall:
    print("   ", s)

# Cross-check: discovered pages not in index
slug_set = set(indexed_slugs)
extra = [l for l in page_links if l not in slug_set]
print("=== DISCOVERED PAGES NOT IN INDEX: %d ===" % len(extra))
for s in extra:
    print("   ", s)

# Duplicate title check
titles = [(r[0], r[2]) for r in results if r[2]]
dups = [t for t, n in Counter([t for _, _, t, _, _, _, _ in results]).items() if n > 1]
print("\nDUPLICATE_TITLES_COUNT:", len(dups))
for t in dups[:20]:
    print("   ", t)

# Missing meta descriptions
no_desc = [r[0] for r in results if not r[4]]
print("PAGES_WITHOUT_META_DESC:", len(no_desc))
for s in no_desc[:20]:
    print("   ", s)

# Missing H1
no_h1 = [r[0] for r in results if not r[3]]
print("PAGES_WITHOUT_H1:", len(no_h1))
for s in no_h1[:20]:
    print("   ", s)

# No JSON-LD
no_schema = [r[0] for r in results if not r[5]]
print("PAGES_WITHOUT_JSONLD:", len(no_schema))
for s in no_schema[:20]:
    print("   ", s)

# HTTP non-200
fails = [(r[0], r[1]) for r in results if r[1] != 200]
print("\nNON-200_COUNT:", len(fails))
for s, st in fails:
    print("   ", s, st)
