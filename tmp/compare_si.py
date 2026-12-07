import json
import os
import re
from collections import Counter

def load(p):
    d = json.load(open(p, encoding="utf-8"))
    pages = d["pages"] if isinstance(d, dict) else d
    return pages

new = load("content/search-index.json")
old = load("site_si.json")
new_slugs = [p["slug"] for p in new]
old_slugs = [p["slug"] for p in old]
new_set, old_set = set(new_slugs), set(old_slugs)
print("new:", len(new_slugs), "unique:", len(new_set))
print("old:", len(old_slugs), "unique:", len(old_set))
print("new subset of old:", new_set <= old_set)
print("new not in old:", len(new_set - old_set))
print("old not in new:", len(old_set - new_set))
print("\nnew slug prefixes:")
print(Counter(s.split("-")[0] if "-" in s else s for s in new_slugs).most_common(15))
print("\nold not in new sample:", sorted(old_set - new_set)[:20])
print("\nnew tail:", new_slugs[-10:])

# local html slugs
local = sorted(f[:-5] + ".html" for f in os.listdir("content") if f.endswith(".html"))
print("\nlocal html:", len(local))
print("local not in new:", len(set(local) - new_set))
print("local not in old:", len(set(local) - old_set))
print("local not in new sample:", sorted(set(local) - new_set)[:30])

# title/meta coverage in new
empty_t = sum(1 for p in new if not p.get("title"))
empty_d = sum(1 for p in new if not p.get("description"))
print("\nnew empty titles:", empty_t, "empty desc:", empty_d)
empty_t_old = sum(1 for p in old if not p.get("title"))
empty_d_old = sum(1 for p in old if not p.get("description"))
print("old empty titles:", empty_t_old, "empty desc:", empty_d_old)