import json, os
d = json.load(open("search-index.json"))["pages"]
idx = {p["slug"] for p in d}
files = {f for f in os.listdir(".") if f.endswith(".html")}
print("local html:", len(files), "index:", len(idx))
print("local not index:", len(files - idx))
print("index not local:", len(idx - files))
open("/tmp/local_not_index.txt", "w").write("\n".join(sorted(files - idx)))
open("/tmp/index_not_local.txt", "w").write("\n".join(sorted(idx - files)))
print("sample local-not-index:", sorted(files - idx)[:20])
print("sample index-not-local:", sorted(idx - files)[:20])