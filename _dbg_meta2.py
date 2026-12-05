import re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

for p in ["/sitemap.xml", "/robots.txt"]:
    req = urllib.request.Request(BASE + p, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        body = r.read().decode("utf-8", "replace")
    print("=====", p, len(body))
    print(body[:600])

print("\n===== repo page01 head =====")
t = open("page01-afford.html", encoding="utf-8", errors="replace").read()
i = t.find('name="description"')
print(repr(t[i-200:i+300]))
print("\n===== repo page19 head =====")
t2 = open("page19-bed-bug-bites.html", encoding="utf-8", errors="replace").read()
i2 = t2.find('name="description"')
print(repr(t2[i2-200:i2+300]))