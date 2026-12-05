import urllib.request, re
BASE = "https://5cd66aa1.knox-demand.pages.dev"
req = urllib.request.Request(BASE + "/sitemap.xml", headers={"User-Agent": "Mozilla/5.0"})
data = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
print("sitemap bytes:", len(data))
locs = re.findall(r"<loc>(.*?)</loc>", data)
print("locs:", len(locs))
print(locs[:10])
print(locs[-5:])