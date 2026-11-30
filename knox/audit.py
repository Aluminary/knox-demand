import json, re, urllib.request, urllib.error

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return None, str(e)

# Load search index
try:
    st, raw = fetch(BASE + "/search-index.json")
    idx = json.loads(raw)["pages"]
    indexed_slugs = [p.get("slug") for p in idx]
    print("=== SEARCH INDEX: %d slugs ===" % len(indexed_slugs))
    for s in indexed_slugs:
        print("   ", s)
except Exception as e:
    print("search-index load error:", e)
    indexed_slugs = []

# Discover internal links from homepage
html = ""
st, html = fetch(BASE + "/")
page_links = set()
for pat in [r'href="([^"]+)"', r'src="([^"]+)"']:
    page_links.update(re.findall(pat, html))
# Only relative links that look like pages, plus index
links = sorted({l for l in page_links if not l.startswith(("http", "#", "?")) and l.endswith(".html")})
print("\n=== DISCOVERED PAGES: %d ===" % len(links))
for l in links:
    print("   ", l)

# Normalize: collect slugs both ways
slug_set = set(indexed_slugs)
for s in list(slug_set):
    if s.endswith(".html"):
        slug_set.add(s[:-5] + ".html")

# Audit each discovered page
print("\n=== AUDIT TABLE ===")
print("%-30s %-6s %-55s %-40s %-30s %-6s %s" % ("Page", "HTTP", "Title", "H1", "Meta", "Schem", "Status"))
for slug in links:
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
    print("%-30s %-6s %-55s %-40s %-30s %-6s %s" % (slug, st, t[:53], h[:38], d[:28], s, status))

# Cross-check: slugs in index but not fetched
shortfall = [s for s in indexed_slugs if s not in links]
print("\n=== INDEX SLUGS MISSING FROM DISCOVERED LINKS: %d ===" % len(shortfall))
for s in shortfall:
    print("   ", s)

# Cross-check: discovered pages not in index
extra = [l for l in links if l not in slug_set]
print("=== DISCOVERED PAGES NOT IN INDEX: %d ===" % len(extra))
for s in extra:
    print("   ", s)
