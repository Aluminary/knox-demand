import json, os

base = r"C:\Users\Nathans first comput\knox"
live_si = json.load(open(os.path.join(base, "_live_search-index.json"), encoding="utf-8-sig"))["pages"]
local_si = json.load(open(os.path.join(base, "content", "search-index.json"), encoding="utf-8-sig"))["pages"]
live_slugs = {p["slug"] for p in live_si}
local_slugs = {p["slug"] for p in local_si}
print("live SI:", len(live_si), "local SI:", len(local_si))
print("local entries in live SI:", len(local_slugs & live_slugs))
print("local entries not in live SI:", len(local_slugs - live_slugs))
print("live entries not in local SI:", len(live_slugs - local_slugs))
print("local with description:", sum(1 for p in local_si if p.get("description")))
print("local with keywords:", sum(1 for p in local_si if p.get("keywords")))
print("live with description:", sum(1 for p in live_si if p.get("description")))
print("live with keywords:", sum(1 for p in live_si if p.get("keywords")))
print("local not in live (broken candidates):", sorted(local_slugs - live_slugs))
print("local ids:", sorted({p.get('id') for p in local_si})[:5], "...", sorted({p.get('id') for p in local_si})[-5:])
print("live ids non-null:", sum(1 for p in live_si if p.get('id') is not None))
