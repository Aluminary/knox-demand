import json, os

BASE = "C:/Users/Nathans first comput/knox"
content_dir = os.path.join(BASE, "content")
index_file = os.path.join(BASE, "knoxdemand/search-index.json")

# All html files in content/
content_html = []
for root, dirs, files in os.walk(content_dir):
    for f in files:
        if f.endswith(".html"):
            rel = os.path.relpath(os.path.join(root, f), content_dir)
            content_html.append(rel.replace("\\", "/"))
print("CONTENT_HTML_COUNT:", len(content_html))

# Load search index
with open(index_file) as f:
    idx = json.load(f)["pages"]
indexed_slugs = [p.get("slug") for p in idx]
print("INDEXED_SLUGS:", len(indexed_slugs))

indexed_set = set(indexed_slugs)
content_set = set(content_html)

# Slugs in index but not in content dir
only_index = indexed_set - content_set
print("INDEXED_NOT_IN_CONTENT:", len(only_index))
for s in sorted(only_index)[:20]:
    print("   ", s)

# Files in content but not in index
only_content = content_set - indexed_set
print("CONTENT_NOT_IN_INDEX:", len(only_content))
for s in sorted(only_content)[:20]:
    print("   ", s)
