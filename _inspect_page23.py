import re, os, json

p = "page23_hvac-furnace-repair.html"
loc = open(p, encoding="utf-8", errors="ignore").read()
print("local file bytes:", len(loc))
print("local words:", len(re.findall(r"\w+", re.sub(r"<[^>]+>", " ", loc))))
print("\n-- local body snippet --")
print(loc[:1500])

print("\n-- live raw snippets --")
import urllib.request
req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/page23_hvac-furnace-repair.html", headers={"User-Agent": "Mozilla/5.0"})
h = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
print("live bytes:", len(h))
for m in re.finditer(r"furnace", h, re.I):
    s = max(0, m.start()-120); print("...", re.sub(r"\s+", " ", h[s:m.start()+200])[:320], "\n")
    if m.start() > 20000: break
print("\nscript tags:", re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', h)[:10])
print("data attrs:", re.findall(r'data-[a-z-]+=["\'][^"\']*["\']', h)[:10])
print("fetch/api mentions:", re.findall(r'fetch\([^)]*\)|xmlhttprequest|/api/[a-z\-/]*', h, re.I)[:10])