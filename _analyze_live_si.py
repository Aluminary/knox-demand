import json, os

base = r"C:\Users\Nathans first comput\knox"
live_si = json.load(open(os.path.join(base, "_live_search-index.json"), encoding="utf-8-sig"))["pages"]
audit = json.load(open(os.path.join(base, "_audit_fresh_5cd.json"), encoding="utf-8"))["results"]
by_slug = {r["slug"]: r for r in audit}
all_slugs = set(by_slug)
si_slugs = {p["slug"] for p in live_si}

print("live SI entries:", len(live_si), "unique:", len(si_slugs))
print("audited pages:", len(all_slugs))
print("SI not in audited:", sorted(si_slugs - all_slugs)[:20], "count", len(si_slugs - all_slugs))
print("audited not in SI:", len(all_slugs - si_slugs))
print(sorted(all_slugs - si_slugs))
print("\nSI entries with description:", sum(1 for p in live_si if p.get("description")))
print("SI entries with keywords:", sum(1 for p in live_si if p.get("keywords")))
print("SI entries with both:", sum(1 for p in live_si if p.get("description") and p.get("keywords")))
print("SI description length min/avg/max:", min(len(p.get("description","")) for p in live_si),
      round(sum(len(p.get("description","")) for p in live_si)/len(live_si),1),
      max(len(p.get("description","")) for p in live_si))
print("SI keyword count distribution:", {n: sum(1 for p in live_si if len(p.get('keywords',[]))==n) for n in sorted({len(p.get('keywords',[])) for p in live_si})[:10]})

# title/desc match live
tm = 0
dm = 0
mism = []
for p in live_si:
    r = by_slug.get(p["slug"])
    if not r:
        continue
    if p.get("title") == r.get("title"):
        tm += 1
    else:
        mism.append((p["slug"], p.get("title","")[:50], r.get("title","")[:50]))
    if p.get("description") == r.get("desc"):
        dm += 1
print("\nSI title == live title:", tm, "/", sum(1 for p in live_si if p["slug"] in by_slug))
print("SI desc == live desc:", dm, "/", sum(1 for p in live_si if p["slug"] in by_slug))
print("title mismatches:", len(mism), mism[:5])

# ids
ids = [p.get("id") for p in live_si]
print("\nid min/max:", min(i for i in ids if isinstance(i,int)), max(i for i in ids if isinstance(i,int)))
print("ids null:", sum(1 for i in ids if i is None))
