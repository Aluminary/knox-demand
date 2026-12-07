import re, urllib.request

url = "https://5cd66aa1.knox-demand.pages.dev/page01-afford"
html = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read().decode("utf-8", "ignore")
print("len", len(html))
print("has rel canonical:", 'rel="canonical"' in html)
m = re.search(r'<link[^>]*canonical[^>]*>', html, re.I)
print("tag:", m.group(0)[:200] if m else None)
m2 = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html, re.I)
print("regex1:", m2.group(1)[:120] if m2 else None)
links = re.findall(r"<link[^>]*>", html, re.I)[:6]
for t in links:
    print("  ", t[:180])
