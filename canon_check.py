import urllib.request, re

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/page01-afford.html", headers={"User-Agent": "Mozilla/5.0"})
body = urllib.request.urlopen(req, timeout=15).read().decode()
m = re.findall(r'<link[^>]*rel=["\']canonical["\'][^>]*>', body, re.I)
print("Canonical tags found:", len(m))
for x in m[:3]:
    print(x[:150])
