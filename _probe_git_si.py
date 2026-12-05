#!/usr/bin/env python3
import json, os, re, subprocess, collections

# extras breakdown
d = json.load(open("search-index.json", encoding="utf-8"))
index_norm = {re.sub(r"\.html?$", "", p["slug"]).lower() for p in d["pages"]}
root = {f for f in os.listdir(".") if f.endswith(".html")}
root_norm = {re.sub(r"\.html?$", "", f).lower() for f in root}
extras = sorted(root_norm - index_norm)
print("extras:", len(extras))
nonpage = [e for e in extras if not re.match(r"^page\d+", e)]
print("non-page extras:", len(nonpage), nonpage)
pageextras = [e for e in extras if re.match(r"^page\d+", e)]
print("page### extras:", len(pageextras))
print("lowest page extras:", pageextras[:10])
print("highest page extras:", pageextras[-10:])

print("\n=== sitemap/robots git history ===")
for f in ["sitemap.xml", "robots.txt"]:
    print(f"\n--- {f} ---")
    out = subprocess.run(["git", "log", "--oneline", "--", f], capture_output=True, text=True).stdout.splitlines()
    print("commits:", len(out))
    print("\n".join(out[:8]))
    if out:
        # show first commit's version header
        first = out[-1].split()[0]
        show = subprocess.run(["git", "show", f"{first}:{f}"], capture_output=True, text=True).stdout
        print("first commit:", first, "len:", len(show), "starts:", show[:120].replace("\n", " "))

print("\n=== 3cae537a deployment ===")
import urllib.request
for p in ["/", "/page01-afford", "/sitemap.xml"]:
    try:
        req = urllib.request.Request(f"https://3cae537a.knox-demand.pages.dev{p}", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            body = r.read().decode("utf-8", "replace")
            t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
            print(p, r.status, r.headers.get("content-type"), len(body), "title:", re.sub(r"\s+", " ", t.group(1)).strip() if t else None)
    except Exception as e:
        print(p, "ERR", e)
