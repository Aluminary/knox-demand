import re, urllib.request
url = "https://5cd66aa1.knox-demand.pages.dev/page01-afford.html"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 audit"})
body = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
print("len", len(body))
print(re.findall(r"<meta[^>]*>", body, re.I)[:6])
m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\'][^>]*>', body, re.S | re.I)
print("first regex:", bool(m))
if m:
    print(repr(m.group(1)[:120]))