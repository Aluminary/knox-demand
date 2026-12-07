import json, re
from collections import defaultdict

rows = json.load(open("_audit/final_20261206_1945.json", encoding="utf-8"))
index = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si = {p["slug"]: p for p in index}

def is_template(path):
    return bool(re.match(r"^page\d+_[a-z0-9\-]+\.html$", path)) and path != "page08-electrical.html"

hand = [r for r in rows if r["path"] in si and not is_template(r["path"])]
tpl = [r for r in rows if r["path"] in si and is_template(r["path"])]
print("indexed:", len([r for r in rows if r["path"] in si]), "templates:", len(tpl), "hand:", len(hand))
print("\nHAND-WRITTEN INDEX ENTRIES:")
for r in sorted(hand, key=lambda x: x["path"]):
    e = si.get(r["path"], {})
    print(f"{r['path']:42} id={e.get('id')!s:4} desc_len={len(e.get('description') or ''):4} empty={not e.get('description')} page_meta_len={r.get('meta_len')} title={r['title'][:60]}")

print("\nTEMPLATE META LENGTHS:")
lens = [r["meta_len"] for r in tpl]
print("min", min(lens), "max", max(lens), "avg", round(sum(lens)/len(lens), 1), "count", len(lens))
print("templates with empty meta:", sum(1 for r in tpl if not r.get("meta")))

print("\nINDEX STATS:")
print("entries", len(index), "unique", len({p['slug'] for p in index}))
print("empty desc", sum(1 for p in index if not p.get("description")))
print("no id", sum(1 for p in index if not p.get("id")))
print("with id", sum(1 for p in index if p.get("id") is not None))
print("ids", sorted(p["id"] for p in index if p.get("id") is not None))
print("non-empty desc pages:", [p["slug"] for p in index if p.get("description")])

print("\nGROUPS (all rows):")
groups = defaultdict(list)
for r in rows:
    if r.get("title"):
        groups[r["title"]].append(r["path"])
dups = {t: v for t, v in groups.items() if len(v) > 1}
print("dup groups", len(dups), "pages", sum(len(v) for v in dups.values()))
for t, v in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:8]:
    print(len(v), repr(t[:90]), v[:3])
