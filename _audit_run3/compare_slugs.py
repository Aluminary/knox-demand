import json, os, re
d = json.load(open("/tmp/si.json"))
si = {p["slug"] for p in d["pages"]}
files = {f for f in os.listdir(".") if f.endswith(".html")}
print("local html:", len(files))
print("search index:", len(si))
print("local not in SI:", len(files - si))
for f in sorted(files - si)[:60]:
    print("  ", f)
print("SI not local:", len(si - files))
for f in sorted(si - files)[:30]:
    print("  ", f)