import re, urllib.request
BASE = "https://5cd66aa1.knox-demand.pages.dev"
for i in range(1, 19):
    slug = f"page{i:02d}-" if False else None
slugs = [f"page{i:02d}" for i in range(1, 19)]
import json
d = json.load(open("/tmp/si.json"))
bypref = {}
for p in d["pages"]:
    m = re.match(r"page(\d+)-", p["slug"])
    if m:
        bypref.setdefault(int(m.group(1)), []).append(p["slug"])

for n in range(1, 19):
    slugs_here = bypref.get(n, [])
    if not slugs_here:
        print(n, "NO SLUG"); continue
    for slug in slugs_here[:1]:
        try:
            req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0 audit"})
            b = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
        except Exception as e:
            print(n, slug, "ERR", e); continue
        proper = re.findall(r'<meta[^>]*name=["\']description["\'][^>]*content=["\'](.*?)["\'][^>]*>', b, re.S | re.I)
        broken = re.findall(r'(?<!<meta )name=["\']description["\'][^>]*>', b, re.I)
        print(n, slug, "proper:", len(proper), "broken:", len(broken), "len:", len(b))