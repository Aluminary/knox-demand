import urllib.request, re, html as h

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/page01-afford.html", headers={"User-Agent": "Mozilla/5.0"})
body = urllib.request.urlopen(req, timeout=15).read().decode()

print("TITLE:", re.search(r'<title[^>]*>(.*?)</title>', body, re.I).group(1).strip())
m = re.search(r'<meta name="description" content="(.*?)"', body)
print("META:", m.group(1) if m else None)
m = re.findall(r'<h1[^>]*>(.*?)</h1>', body, re.S | re.I)
print("H1:", h.unescape(m[0]).strip() if m else None)
print("SCHEMA:", "Y" if re.search(r'<script[^>]+application/ld\+json', body, re.I) else "n")
print("CANONICAL:", re.findall(r'<link[^>]*rel=["\']canonical["\'][^>]*>', body, re.I))
