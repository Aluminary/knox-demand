import re, sys, os

path = sys.argv[1]
h = open(path, encoding="utf-8", errors="replace").read()
hrefs = re.findall(r'href=["\']([^"\']+)["\']', h, re.I)
print("file:", path, "len:", len(h))
print("total hrefs:", len(hrefs))
internal = [x for x in hrefs if x.startswith("/") and not x.startswith("//")]
print("root-relative internal:", len(internal))
for x in internal[:40]:
    print("   ", x)
print("hash anchors:", sum(1 for x in hrefs if x == "#"))
print("external:", [x for x in hrefs if x.startswith("http") and "knox-demand" not in x][:5])
print("canonical tags:", len(re.findall(r'rel=["\']canonical', h, re.I)))
print("og: url:", re.findall(r'property="og:url"[^>]*', h)[:1])