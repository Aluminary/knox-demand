import json, re, urllib.request, sys

base = "https://5cd66aa1.knox-demand.pages.dev"
idx_path = "search-index.json"

with open(idx_path) as f:
    idx = json.load(f)["pages"]

indexed_slugs = [p.get("slug") for p in idx]
print("INDEXED SLUGS (%d):" % len(indexed_slugs))
for s in indexed_slugs:
    print("  ", s)

# Fetch homepage and find all internal page links
html = urllib.request.urlopen(base + "/", timeout=30).read().decode("utf-8", "ignore")
links = set(re.findall(r'href="([^"]+)"', html))
page_links = sorted({l for l in links if not l.startswith("#") and not l.startswith("http")})
print("\nINTERNAL PAGE LINKS (%d):" % len(page_links))
for l in page_links:
    print("  ", l)
