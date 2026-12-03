import urllib.request, re, html as h

URL = "https://5cd66aa1.knox-demand.pages.dev"
req = urllib.request.Request(URL + "/page01-afford.html", headers={"User-Agent": "Mozilla/5.0"})
body = urllib.request.urlopen(req, timeout=15).read().decode()

m = re.search(r'<title[^>]*>(.*?)</title>', body, re.I)
print("TITLE:", h.unescape(m.group(1)).strip() if m else None)

m = re.findall(r'<h1[^>]*>(.*?)</h1>', body, re.S | re.I)
print("H1:", h.unescape(m[0]).strip() if m else None)

m = re.search(r'<meta name="description" content="(.*?)"', body)
print("META:", m.group(1) if m else None)

if "application/ld+json" in body:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', body, re.S | re.I)
    print("SCHEMA present, length:", len(m.group(1)) if m else None)
else:
    print("SCHEMA absent")

m = re.search(r'<link rel="canonical" href="(.*?)"', body)
print("CANONICAL:", m.group(1) if m else None)

# Count h1 occurrences
print("H1 count:", len(re.findall(r'<h1', body, re.I)))
print("title count:", len(re.findall(r'<title', body, re.I)))
