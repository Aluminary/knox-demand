import json, os

si = json.load(open("/tmp/si_live.json", encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}
print("search index entries:", len(si_slugs))

content = {}
for fn in os.listdir("content"):
    if fn.lower().endswith(".html"):
        content[fn] = os.path.join("content", fn)

print("content html files:", len(content))
print("in content not in index:", len(set(content) - si_slugs))
for f in sorted(set(content) - si_slugs):
    print("  ONLY-CONTENT:", f)
print("in index not in content:", len(si_slugs - set(content)))
for f in sorted(si_slugs - set(content))[:30]:
    print("  ONLY-INDEX:", f)

# root html files that look like real pages (exclude audit/temp/test names)
root = {f for f in os.listdir(".") if f.lower().endswith(".html")}
real = {f for f in root if not f.startswith("_") and "audit" not in f.lower() and "test" not in f.lower() and f not in ("sitemap.xml",)}
print("\nroot real-ish html:", len(real))
print("root not in index:", len(real - si_slugs))
for f in sorted(real - si_slugs)[:40]:
    print("  ROOT-NOT-INDEXED:", f)
print("index not on root:", len(si_slugs - real))