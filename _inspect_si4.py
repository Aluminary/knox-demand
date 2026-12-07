import json, collections
d = json.load(open("/tmp/si_live.json"))
pages = d["pages"]
print("count", len(pages))
ids = [p.get("id") for p in pages]
print("id types", collections.Counter(type(x).__name__ for x in ids))
print("first ids", ids[:30])
print("non-null ids", [(i, x) for i, x in enumerate(ids) if x is not None][:30])
keysets = collections.Counter(tuple(sorted(p.keys())) for p in pages)
print("keysets:")
for k, n in keysets.most_common(10):
    print(n, k)
print("body_keywords count", sum(1 for p in pages if p.get("body_keywords")))
print("nonempty desc", sum(1 for p in pages if p.get("description")))
print("nonempty keywords", sum(1 for p in pages if p.get("keywords")))
print("with body_keywords slugs:", [p.get("slug") for p in pages if p.get("body_keywords")][:20])
