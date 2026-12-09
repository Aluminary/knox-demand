import json, re, os, html

rows = json.load(open("tools/site_audit.json", encoding="utf-8"))
sm = open("content/sitemap.xml", encoding="utf-8").read()
paths = {u.split("/")[-1] for u in re.findall(r"<loc>([^<]+)</loc>", sm)}
redir = set()
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        redir.add(line.split()[0].lstrip("/"))

print("-- no FAQ")
for r in rows:
    if not r["faq"]:
        print(r["file"], r["words"], "live" if r["file"] in paths else ("redirect" if r["file"] in redir else "other"))

print("-- no 2026 date")
for r in rows:
    if not r["updated_2026"]:
        print(r["file"], r["words"], "live" if r["file"] in paths else ("redirect" if r["file"] in redir else "other"))

print("-- page12-pests")
for r in rows:
    if r["file"] == "page12-pests.html":
        print(r["file"], r["words"], r["title"], r["desc_len"], "live" if r["file"] in paths else "not live")