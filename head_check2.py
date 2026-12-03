import urllib.request, re

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/", headers={"User-Agent": "Mozilla/5.0"})
body = urllib.request.urlopen(req, timeout=15).read().decode()

links = re.findall(r'<link[^>]*>', body, re.I)
for t in links:
    if 'canonical' in t.lower() or 'robots' in t.lower() or 'sitemap' in t.lower():
        print(t[:200])
print("---")
# also check search-index.json for the canonical pages
