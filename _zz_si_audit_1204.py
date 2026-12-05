import json
from collections import Counter

SI = json.load(open("search-index.json"))["pages"]
ids = [p.get("id") for p in SI]
print("entries:", len(SI))
print("unique ids:", len(set(ids)), "dup id count:", len(ids) - len(set(ids)))
print("id range:", min(ids), max(ids))
print("missing ids:", sorted(set(range(len(ids))) - set(ids))[:20])
print("id types:", Counter(type(i).__name__ for i in ids))
req = ("id","slug","title","description","keywords","body_keywords")
missing_fields = [(p.get("id"), p.get("slug"), [k for k in req if k not in p]) for p in SI if not all(k in p for k in req)]
print("entries missing required fields:", len(missing_fields))
for m in missing_fields[:10]:
    print("  ", m)
print("\nfirst 3:", json.dumps(SI[:3], ensure_ascii=False)[:600])
print("ids sample:", ids[:10], "...", ids[-5:])