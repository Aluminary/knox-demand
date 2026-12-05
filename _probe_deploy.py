#!/usr/bin/env python3
import urllib.request, re, os, json, subprocess

BASE = "https://5cd66aa1.knox-demand.pages.dev"
d = json.load(open("search-index.json", encoding="utf-8"))
index_slugs = {p["slug"] for p in d["pages"]}
root = {f for f in os.listdir(".") if f.endswith(".html")}

def get(path, timeout=15):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

print("=== live about/glossary variants ===")
for p in ["/about", "/about.html", "/glossary", "/glossary.html", "/search", "/search.html"]:
    st, body = get(p)
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    print(f"{p:25} {st} len={len(body):6} title={re.sub(chr(92)+'s+',' ',t.group(1)).strip() if t else None!r}")

print("\n=== git tracked html count ===")
out = subprocess.run(["git", "ls-files", "*.html"], capture_output=True, text=True).stdout.split()
print("tracked:", len(out))
tracked = {os.path.basename(x) for x in out}
print("root files not tracked:", len(root - tracked))
print(sorted(root - tracked)[:20])
print("index slugs not tracked:", len([s for s in index_slugs if s not in tracked]))
print("sample index not tracked:", [s for s in index_slugs if s not in tracked][:10])

print("\n=== is 479th extra live? ===")
extra = sorted({re.sub(r"\.html?$", "", f).lower() for f in root} - {re.sub(r"\.html?$", "", s).lower() for s in index_slugs})
for e in extra[-5:]:
    st, body = get("/" + e)
    print(e, st, len(body), "homepage" if "Every Homeowner Question, Answered — in Plain English" in body else "real")
