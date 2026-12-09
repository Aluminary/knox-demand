import json

d = json.load(open("content/search-index.json", encoding="utf-8"))
print("index:", len(d["pages"]))
want = {
    "page82_doors-doors-repair.html",
    "page134_storage-storage-repair.html",
    "page244_computer-computer-repair.html",
}
for p in d["pages"]:
    if p["slug"] in want:
        print(p["slug"], "|", p["title"], "|", len(p["description"]))