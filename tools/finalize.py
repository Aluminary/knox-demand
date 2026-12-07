import os, re, json

ROOT = "content"
srcs = set()
for line in open(f"{ROOT}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

live = ["/" if f == "index.html" else "/" + f for f in sorted(os.listdir(ROOT)) if f.endswith(".html") and f not in srcs]

d = json.load(open(f"{ROOT}/search-index.json", encoding="utf-8"))
before = len(d["pages"])
d["pages"] = [p for p in d["pages"] if p.get("slug") not in srcs]
print("pruned index entries:", before - len(d["pages"]))
by = {p["slug"]: p for p in d["pages"]}
updated = 0
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html") or f in srcs:
        continue
    p = by.get(f)
    if not p:
        continue
    h = open(f"{ROOT}/{f}", encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    desc = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    nt = re.sub(r"\s+", " ", t.group(1)).strip() if t else p.get("title", f)
    nd = desc.group(1) if desc else p.get("description", "")
    if p.get("title") != nt or p.get("description") != nd:
        p["title"], p["description"] = nt, nd
        updated += 1
print("updated index entries:", updated)
added = 0
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html") or f in srcs:
        continue
    if f in by:
        continue
    h = open(f"{ROOT}/{f}", encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    desc = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    d["pages"].append({
        "id": max([int(p.get("id", 0)) for p in d["pages"]] + [0]) + 1,
        "title": re.sub(r"\s+", " ", t.group(1)).strip() if t else f,
        "slug": f,
        "description": desc.group(1) if desc else "",
        "keywords": [], "body_keywords": [],
    })
    added += 1
json.dump(d, open(f"{ROOT}/search-index.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)

out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="https://www.sitemaps.org/schemas/sitemap/0.9">']
for u in live:
    pri = "1.0" if u == "/" else ("0.9" if u in ("/browse.html", "/search.html") else "0.7")
    out.append(f"  <url>\n    <loc>https://3cae537a.knox-demand.pages.dev{u}</loc>\n    <lastmod>2026-12-06</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{pri}</priority>\n  </url>")
out.append("</urlset>")
open(f"{ROOT}/sitemap.xml", "w", encoding="utf-8").write("\n".join(out) + "\n")

print("live:", len(live), "index:", len(d["pages"]), "added:", added)