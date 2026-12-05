#!/usr/bin/env python3
import json

d = json.load(open("content/search-index.json", encoding="utf-8"))
p = d.get("pages", d) if isinstance(d, dict) else d
print("local index entries:", len(p))
print("local empty descriptions:", sum(1 for x in p if not (x.get("description") or "").strip()))
print("local unique slugs:", len({x.get("slug") for x in p}))
print("local has search.html:", any(x.get("slug") == "search.html" for x in p))