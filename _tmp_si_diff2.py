import json, os, urllib.request, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
si = json.load(open("search-index.json"))["pages"]
si_slugs = [p["slug"] for p in si]

print("SI sample:", si_slugs[:5], "...", si_slugs[-5:])
print("SI total:", len(si_slugs))

root = sorted(f for f in os.listdir(".") if f.endswith(".html"))
print("\nroot files not matching pageNN or content-ish names (sample):")
odd = [f for f in root if not (f.startswith("page") and f[4:8].isdigit())]
print(len(odd))
print(odd[:60])

print("\ncontent files sample:", sorted(os.listdir("content"))[:10])
print("content count:", len([f for f in os.listdir("content") if f.endswith('.html')]))

# check robots and sitemap with UA
req = urllib.request.Request(BASE + "/robots.txt", headers={"User-Agent": "Mozilla/5.0"})
try:
    print("\nrobots:", urllib.request.urlopen(req, timeout=20).read()[:500].decode())
except Exception as e:
    print("robots ERR", e)

req2 = urllib.request.Request(BASE + "/sitemap.xml", headers={"User-Agent": "Mozilla/5.0"})
try:
    print("\nsitemap:", urllib.request.urlopen(req2, timeout=20).read()[:500].decode())
except Exception as e:
    print("sitemap ERR", e)