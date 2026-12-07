import json, subprocess, os

old = subprocess.check_output(["git", "show", "HEAD~1:content/search-index.json"]).decode()
new = open("content/search-index.json", encoding="utf-8").read()

def stats(txt, label):
    d = json.loads(txt)
    pages = d.get("pages", [])
    print(label, "keys:", list(d.keys())[:6])
    print(label, "pages:", len(pages))
    print(label, "sample keys:", list(pages[0].keys()) if pages else None)
    slugs = [p.get("slug") for p in pages]
    print(label, "unique slugs:", len(set(slugs)))
    return d

stats(old, "OLD")
stats(new, "NEW")
print("old bytes:", len(old), "new bytes:", len(new))