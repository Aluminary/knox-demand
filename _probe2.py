import json, os

root = r"C:\Users\Nathans first comput\knox"
print("ROOT EXISTS:", os.path.exists(root))

d = json.load(open(os.path.join(root, "search-index.json")))
pages = d.get("pages", [])
print("TOTAL PAGES:", len(pages))
print("KEYS:", list(d.keys()))
slugs = [p.get("slug") for p in pages]
print("SLUG COUNT:", len(slugs))
print("--- FIRST 20 SLUGS ---")
for s in slugs[:20]:
    print(repr(s))
print("--- UNIQUE:", len(set(slugs)))

htmls = []
for dirpath, _, files in os.walk(os.path.join(root, "content")):
    for f in files:
        if f.endswith(".html"):
            htmls.append(os.path.relpath(os.path.join(dirpath, f), root))
for f in os.listdir(root):
    if f.endswith(".html"):
        htmls.append(f)
print("--- CONTENT HTML FILES:", len(htmls))
print("TOTAL UNIQUE HTML:", len(set(htmls)))
