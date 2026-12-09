import os, re

skip = set()
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        skip.add(line.split()[0].lstrip("/"))

site_pages = {"index.html", "browse.html", "search.html", "contact.html", "terms.html", "glossary.html", "404.html"}
files = []
for f in sorted(os.listdir("content")):
    if f.endswith(".html") and f not in skip and f not in site_pages:
        files.append(f)

sm = open("content/sitemap.xml", encoding="utf-8").read()
paths = {u.split("/")[-1] for u in re.findall(r"<loc>([^<]+)</loc>", sm)}

print("generated pages", len(files))
print("not in sitemap", [f for f in files if f not in paths])
print("sitemap pages", len([p for p in paths if p.startswith("page")]))
print("in sitemap but not generated", [p for p in paths if p.startswith("page") and p not in files][:10])