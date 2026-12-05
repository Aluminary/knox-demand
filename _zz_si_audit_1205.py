import json
from collections import Counter

SI = json.load(open("search-index.json"))["pages"]
print("entries:", len(SI))
print("keys sample:", list(SI[0].keys()))
ids = [p.get("id", "MISSING") for p in SI]
print("unique ids (incl MISSING):", len(set(ids)))
print("id counts top:", Counter(ids).most_common(10))
print("entries with no id:", sum(1 for p in SI if "id" not in p))
print("entries with id None:", sum(1 for p in SI if p.get("id") is None))
req = ("id","slug","title","description","keywords","body_keywords")
missing = [(p.get("id"), p.get("slug"), [k for k in req if k not in p]) for p in SI if not all(k in p for k in req)]
print("entries missing required fields:", len(missing))
for m in missing[:8]:
    print("  ", m)
print("\nfirst 2:", json.dumps(SI[:2], ensure_ascii=False)[:500])
print("last 1:", json.dumps(SI[-1:], ensure_ascii=False)[:500])