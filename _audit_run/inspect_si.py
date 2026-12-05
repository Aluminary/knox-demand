import json, os, glob

SI = "_audit_run/si.json"
d = json.load(open(SI, encoding="utf-8"))
print("top keys:", list(d.keys())[:12])
pages = d.get("pages") or d.get("entries") or []
print("pages count:", len(pages))
if pages:
    print("first entry keys:", list(pages[0].keys()))
    print(json.dumps(pages[0], indent=1)[:800])