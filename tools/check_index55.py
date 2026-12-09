import json, os

root = "content"
d = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
empty = [p for p in d["pages"] if not p.get("description")]
print("pages:", len(d["pages"]), "empty description:", len(empty))
for p in empty[:25]:
    print(" ", p.get("slug"), "|", (p.get("title") or "")[:70])