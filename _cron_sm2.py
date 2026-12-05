import urllib.request
BASE = "https://5cd66aa1.knox-demand.pages.dev"
req = urllib.request.Request(BASE + "/sitemap.xml", headers={"User-Agent": "Mozilla/5.0"})
data = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
print(data[:3000])