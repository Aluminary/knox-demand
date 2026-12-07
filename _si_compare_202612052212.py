import json, os, re, datetime

d = json.load(open("search-index.json", encoding="utf-8"))
slugs = [p["slug"] for p in d["pages"]]
print("si pages", len(slugs), "unique", len(set(slugs)))

content = {f for f in os.listdir("content") if f.endswith(".html")}
root = {f for f in os.listdir(".") if f.endswith(".html") and re.match(r"^page\d+", f)}
print("content html", len(content), "root page html", len(root))

print("si not in content:", [s for s in slugs if s not in content][:30])
print("content not in si:", sorted(content - set(slugs))[:50])
print("root page not in si:", sorted(root - set(slugs))[:50])