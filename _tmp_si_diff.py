import json, os, re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
si = json.load(open("search-index.json"))["pages"]
si_slugs = [p["slug"] for p in si]
si_set = set(si_slugs)

def norm(s):
    return s[:-5] if s.endswith(".html") else s

si_norm = {norm(s) for s in si_slugs}

root = sorted(f for f in os.listdir(".") if f.endswith(".html"))
cont = sorted(f for f in os.listdir("content") if f.endswith(".html"))
root_norm = {norm(f) for f in root}
cont_norm = {norm(f) for f in cont}

print("root html:", len(root), "unique:", len(root_norm))
print("content html:", len(cont), "unique:", len(cont_norm))
print("SI pages:", len(si), "unique:", len(si_norm))

print("\n-- content not in SI (", len(cont_norm - si_norm), "):")
print(sorted(cont_norm - si_norm)[:40])
print("\n-- SI not in content (", len(si_norm - cont_norm), "):")
print(sorted(si_norm - cont_norm)[:40])
print("\n-- root not in content (", len(root_norm - cont_norm), "):")
print(sorted(root_norm - cont_norm)[:40])

print("\n-- sitemap live:")
try:
    print(urllib.request.urlopen(BASE + "/sitemap.xml", timeout=20).read()[:800].decode())
except Exception as e:
    print("ERR", e)