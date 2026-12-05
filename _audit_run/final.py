import json, collections, re, urllib.request

d = json.load(open("_audit_run/full.json", encoding="utf-8"))
ok = [r for r in d if r["status"] == 200]

print("=== 15 pages with NO meta description ===")
for r in sorted(ok, key=lambda x: x["slug"]):
    if r["mlen"] == 0:
        print(f"  {r['slug']:45s} titlelen={r['tlen']}")

print("\n=== pages with title 50-60 ===")
for r in sorted(ok, key=lambda x: x["slug"]):
    if 50 <= r["tlen"] <= 60:
        print(f"  {r['slug']:45s} {r['tlen']} | {r['title'][:80]}")

print("\n=== pages with meta 150-160 ===")
for r in sorted(ok, key=lambda x: x["slug"]):
    if 150 <= r["mlen"] <= 160:
        print(f"  {r['slug']:45s} {r['mlen']}")

print("\n=== title length buckets ===")
b = collections.Counter((r["tlen"] // 10) * 10 for r in ok)
for k in sorted(b):
    print(f"  {k:3d}-{k+9:3d}: {b[k]}")

print("\n=== meta length buckets ===")
b2 = collections.Counter((r["mlen"] // 10) * 10 for r in ok)
for k in sorted(b2):
    print(f"  {k:3d}-{k+9:3d}: {b2[k]}")

print("\n=== schema ===")
print("  counts:", collections.Counter(tuple(r["types"]) for r in ok))
print("  pages with 2 blocks:", [r["slug"] for r in ok if r["ld"] == 2])

print("\n=== 3cae537a sitemap check ===")
def get(u):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

try:
    x = get("https://3cae537a.knox-demand.pages.dev/sitemap.xml").decode("utf-8", "replace")
    urls = re.findall(r"<loc>(.*?)</loc>", x)
    print("  sitemap urls:", len(urls))
    print("  sample:", urls[:2])
    print("  has about.html:", any("about.html" in u for u in urls))
    print("  has glossary:", any("glossary" in u for u in urls))
    print("  has page08:", any("page08-electrical" in u for u in urls))
    print("  has search.html:", any("search.html" in u for u in urls))
    print("  hosts:", set(u.split("/")[2] for u in urls))
except Exception as e:
    print("  sitemap error:", e)