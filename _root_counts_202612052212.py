import os, re, requests

root = {f for f in os.listdir(".") if re.match(r"^page\d+.*\.html$", f)}
content = {f for f in os.listdir("content") if f.endswith(".html")}
import json
si = {p["slug"] for p in json.load(open("search-index.json", encoding="utf-8-sig"))["pages"]}

print("root page html:", len(root))
print("content html:", len(content))
print("SI slugs:", len(si))
print("root - content:", len(root - content))
print("root - SI:", len(root - si))
print("root - content - SI:", len((root - content) - si))
print("content - root:", len(content - root))
print("root-only sample:", sorted(root - content)[:10])

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for p in ["/page100_exterior-exterior-repair-cost.html", "/page101_exterior-exterior-repair-services.html",
          "/page134_foundation-foundation-repair.html", "/page200_fix-fix-repairs.html"]:
    r = requests.get(BASE + p, timeout=30)
    print(p, r.status_code, len(r.content), r.url)