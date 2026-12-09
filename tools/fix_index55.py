import json, os, re
from bs4 import BeautifulSoup

root = "content"
path = os.path.join(root, "search-index.json")
d = json.load(open(path, encoding="utf-8"))
by = {p.get("slug"): p for p in d["pages"]}

srcs = set()
for line in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

changed = 0
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in srcs:
        continue
    soup = BeautifulSoup(open(os.path.join(root, f), encoding="utf-8", errors="ignore").read(), "html.parser")
    t = soup.title.get_text(" ", strip=True) if soup.title else f
    dm = soup.find("meta", attrs={"name": "description"})
    desc = dm.get("content", "") if dm else ""
    p = by.get(f)
    if p is None:
        continue
    new_t = re.sub(r"\s+", " ", t).strip()
    if p.get("title") != new_t or p.get("description") != desc:
        p["title"] = new_t
        p["description"] = desc
        changed += 1

json.dump(d, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("updated:", changed)