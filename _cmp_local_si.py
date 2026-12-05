import os, json, re, collections

root = "C:/Users/Nathans first comput/knox"
local_html = set()
for dirpath, dirs, files in os.walk(root):
    dirs[:] = [d for d in dirs if d not in (".git", "node_modules", ".wrangler", "_audit_work", "_audit_fresh", "tmp", "images", "assets")]
    for f in files:
        if f.endswith(".html"):
            local_html.add(os.path.relpath(os.path.join(dirpath, f), root).replace("\\", "/"))
print("local html total:", len(local_html))
print("local root html:", len([p for p in local_html if "/" not in p]))

si = json.load(open(root + "/search-index.json", encoding="utf-8"))
slugs = [p["slug"] for p in si["pages"]]
print("local search-index pages:", len(slugs))
print("si not local (first 20):", len(set(slugs) - local_html), sorted(set(slugs) - local_html)[:20])
print("local not si:", len(local_html - set(slugs)), sorted(local_html - set(slugs))[:20])

# titles from local html for comparison
def meta(path):
    try:
        h = open(os.path.join(root, path), encoding="utf-8", errors="replace").read()
    except Exception:
        return None
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', h, re.I | re.S)
    return (t.group(1).strip() if t else None, len(m.group(1)) if m else None)

print("\nlocal si vs file title mismatches:")
bad = []
for s in slugs:
    if s in local_html:
        t, ml = meta(s)
        if t and t != si["pages"][slugs.index(s)]["title"]:
            bad.append((s, si["pages"][slugs.index(s)]["title"][:60], t[:60]))
print(len(bad), bad[:5])