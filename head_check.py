import urllib.request, re

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/page01-afford.html", headers={"User-Agent": "Mozilla/5.0"})
body = urllib.request.urlopen(req, timeout=15).read().decode()

# Show all meta tags
meta_tags = re.findall(r'<meta[^>]*>', body, re.I)
print("=== META TAGS ===")
for t in meta_tags:
    print(t[:150])

print("\n=== LINK TAGS ===")
link_tags = re.findall(r'<link[^>]*>', body, re.I)
for t in link_tags:
    print(t[:150])
