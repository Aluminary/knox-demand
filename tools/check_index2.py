import json, subprocess, os

old = json.loads(subprocess.check_output(["git", "show", "HEAD~1:content/search-index.json"]).decode())["pages"]
new = json.load(open("content/search-index.json", encoding="utf-8"))["pages"]
old_slugs = {p["slug"] for p in old}
new_slugs = {p["slug"] for p in new}
print("added:", sorted(new_slugs - old_slugs))
print("removed:", sorted(old_slugs - new_slugs))
print("count field:", json.load(open("content/search-index.json", encoding="utf-8")).get("count"))
print("generated:", json.load(open("content/search-index.json", encoding="utf-8")).get("generated"))
for s in ["page152_footwear-footwear-repair-checklist.html", "page15-checklist.html", "page106_plumbing-repair-plumbing-repair-tips.html"]:
    e = [p for p in new if p["slug"] == s]
    print(s, "->", len(e), e[0]["title"][:70] if e else "")
print("business in index:", any("business" in s for s in new_slugs))
print("index files:", sorted(new_slugs)[:5], "... total", len(new_slugs))