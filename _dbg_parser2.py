import re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

req = urllib.request.Request(BASE + "/page07-toilet", headers={"User-Agent": UA, "Accept-Encoding": "identity"})
with urllib.request.urlopen(req, timeout=20) as r:
    html = r.read().decode("utf-8", "replace")

print("bytes", len(html))
print("--- first 1200 chars ---")
print(html[:1200])
print("--- grep description ---")
for m in re.finditer(r'description', html, re.I):
    print(repr(html[max(0, m.start()-120):m.start()+200]))
    print("...")