import os, json

base = r"C:\Users\Nathans first comput\knox"
root = os.path.join(base)
content = os.path.join(base, "content")

def count_html(d):
    if not os.path.isdir(d):
        return []
    return sorted(f for f in os.listdir(d) if f.lower().endswith(".html"))

root_html = count_html(root)
content_html = count_html(content)
print("root html:", len(root_html))
print("content html:", len(content_html))
print("root sample:", root_html[:10])
print("content sample:", content_html[:10])

si = json.load(open(os.path.join(base, "_live_si.json"), encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}
print("si entries:", len(si_slugs))
local = set()
for f in root_html + content_html:
    local.add(os.path.relpath(os.path.join(base, f), base).replace("\\", "/"))
print("local html total:", len(local))
print("si not local:", len(si_slugs - local))
print("local not si:", len(local - si_slugs))
print("si not local sample:", sorted(si_slugs - local)[:20])
print("local not si sample:", sorted(local - si_slugs)[:20])

# duplicates among root filenames?
print("root dupes:", [f for f in root_html if root_html.count(f) > 1][:5])
print("site dir:", os.path.isdir(os.path.join(base, "site")))