import json, os, glob

ROOT = r"C:/Users/Nathans first comput/knox"
os.chdir(ROOT)
si = json.load(open("search-index.json", encoding="utf-8-sig"))
slugs = [p["slug"] for p in si]
print("SI count", len(si), "unique", len(set(slugs)))
print("SI has search.html:", "search.html" in slugs)
print("SI has index.html:", "index.html" in slugs)

content = sorted(os.path.basename(p) for p in glob.glob("content/*.html"))
print("\ncontent html", len(content))
extra = [c for c in content if c not in set(slugs)]
print("content not in SI (%d):" % len(extra))
for c in extra:
    print("  ", c, os.path.getsize("content/" + c))

missing = [s for s in slugs if not os.path.exists("content/" + s)]
print("\nSI slug not in content (%d):" % len(missing))
for s in missing[:20]:
    print("  ", s)

print("\ncontent size range")
sizes = [os.path.getsize("content/" + c) for c in content]
print(min(sizes), max(sizes))
print("tiny files <1000 bytes:")
for c in content:
    n = os.path.getsize("content/" + c)
    if n < 1000:
        print("  ", c, n)
