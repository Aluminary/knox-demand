import json, re
from collections import defaultdict

rows = json.load(open("_audit/final_20261206_1945.json", encoding="utf-8"))
index = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si = {p["slug"]: p for p in index}

# templates = indexed pages whose title is shared by >1 indexed page
titles = defaultdict(list)
for r in rows:
    if r["path"] in si and r.get("title"):
        titles[r["title"]].append(r["path"])
template_titles = {t for t, v in titles.items() if len(v) > 1}
templates = [r for r in rows if r["path"] in si and r.get("title") in template_titles]
hand = [r for r in rows if r["path"] in si and r.get("title") not in template_titles]
print("indexed", len([r for r in rows if r["path"] in si]), "templates", len(templates), "hand", len(hand))
print("\nHAND WRITTEN:")
for r in sorted(hand, key=lambda x: x["path"]):
    e = si.get(r["path"], {})
    print(f"{r['path']:42} id={e.get('id')!s:4} dlen={len(e.get('description') or ''):4} meta={r.get('meta_len'):4} ld={r.get('ld_types')} h1={r.get('h1_count')} title={r['title'][:70]}")
print("\nTEMPLATE sample titles:")
for t, v in sorted(((t, len(v)) for t, v in titles.items() if t in template_titles), key=lambda kv: -kv[1])[:5]:
    print(v, repr(t[:90]))
print("template groups", len([1 for t in template_titles if t in titles and len(titles[t]) > 1]))
print("template rows", len(templates))
