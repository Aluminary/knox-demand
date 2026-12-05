import urllib.request, re

def get(path):
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev" + path,
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

for slug in ["page01-afford.html", "page04-hvac-filter.html", "index.html"]:
    html = get("/" + slug)
    links = re.findall(r"<link\b[^>]*>", html, re.I)
    print(f"=== {slug} ===")
    for l in links:
        if "canonical" in l.lower() or "sitemap" in l.lower():
            print("  ", l[:250])
    print("   count <link>:", len(links))
    print("   any 'canonical' in html:", "canonical" in html.lower())
    print()