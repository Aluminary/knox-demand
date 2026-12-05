import json, os

fresh = json.load(open(r"C:\Users\Nathans first comput\knox\_audit_work\search-index-live.json", encoding="utf-8"))["pages"]
old = json.load(open(r"C:\Users\Nathans first comput\knox\_live_si.json", encoding="utf-8"))["pages"]
print("fresh entries:", len(fresh), "old entries:", len(old))
print("fresh empty desc:", sum(1 for p in fresh if not p.get("description", "").strip()))
print("old empty desc:", sum(1 for p in old if not p.get("description", "").strip()))
print("fresh slugs == old slugs:", {p["slug"] for p in fresh} == {p["slug"] for p in old})
print("fresh sample:", fresh[0]["slug"], fresh[-1]["slug"])