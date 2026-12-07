import json, os, re

files = [
    "page33_hvac-duct-repair.html",
    "page41_hvac-heat-recovery-ventilator.html",
    "page62_hvac-energy-repair.html",
]
for f in files:
    h = open(f"content/{f}", encoding="utf-8").read()
    desc = re.search(r'name="description" content="([^"]*)"', h, re.I).group(1)
    words = len(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style).*?</\1>", " ", h)).split())
    imgs = re.findall(r'src="([^"]+)"', h)
    print(f"{f[:38]:40} words {words:4} desc {len(desc):3} imgs {imgs} exist {all(os.path.exists('content/' + i) for i in imgs)}")

d = json.load(open("content/search-index.json", encoding="utf-8"))
by = {p["slug"]: p for p in d["pages"]}
for f in files:
    h = open(f"content/{f}", encoding="utf-8").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    if f in by:
        by[f]["title"] = t
        by[f]["description"] = desc
    else:
        d["pages"].append({
            "id": max([int(p.get("id", 0)) for p in d["pages"]] + [0]) + 1,
            "title": t, "slug": f, "description": desc, "keywords": [], "body_keywords": [],
        })
json.dump(d, open("content/search-index.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("index entries:", len(d["pages"]))