import json, os, re, html

si = json.load(open("content/search-index.json", encoding="utf-8"))
print("type", type(si), "len", len(si))
if isinstance(si, list):
    print("sample keys", list(si[0].keys()) if si and isinstance(si[0], dict) else si[:2])
elif isinstance(si, dict):
    print("keys", list(si.keys())[:10])
    first = next(iter(si.values()))
    print("first val", first if not isinstance(first, (dict, list)) else (list(first.keys()) if isinstance(first, dict) else len(first)))