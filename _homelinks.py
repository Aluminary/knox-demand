import requests, re
from urllib.parse import urljoin
BASE = "https://5cd66aa1.knox-demand.pages.dev"
html = requests.get(BASE + "/", timeout=20).text
hrefs = re.findall(r'<a\s+[^>]*href=["\']([^"\']+)["\']', html, re.I)
print("total links:", len(hrefs))
ok = []
for h in hrefs:
    if h.startswith("#"):
        continue
    u = urljoin(BASE + "/", h)
    try:
        r = requests.get(u, timeout=15, allow_redirects=True)
        if r.status_code == 200 and "<html" in r.text[:2000].lower():
            ok.append((h, r.status_code, len(r.content)))
    except Exception as e:
        ok.append((h, "ERR", str(e)[:40]))
print("working:", len(ok))
for x in ok:
    print(x)

# noindex on a bulk page
r = requests.get(BASE + "/page23_hvac-furnace-repair.html", timeout=20, allow_redirects=True)
print("\nbulk status", r.status_code, "noindex:", "noindex" in r.headers.get("x-robots-tag", ""))
