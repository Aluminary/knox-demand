import json, os
os.chdir(r"C:\Users\Nathans first comput\knox")
d = json.load(open("search-index.json", encoding="utf-8"))
print("keys:", list(d.keys()))
pages = d.get("pages", [])
print("pages:", len(pages))
print("first page:", json.dumps(pages[0], ensure_ascii=False)[:600])
slugs = [p.get("slug") for p in pages]
print("unique slugs:", len(set(slugs)))
print("sample slugs:", slugs[:10])
