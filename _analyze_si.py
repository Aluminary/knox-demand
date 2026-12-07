import json, os, re

base = r"C:\Users\Nathans first comput\knox"
content = os.path.join(base, "content")
data = json.load(open(os.path.join(base, "_audit_fresh_5cd.json"), encoding="utf-8"))
res = {r["slug"]: r for r in data["results"]}
si_raw = json.load(open(os.path.join(content, "search-index.json"), encoding="utf-8-sig"))
si = {p["slug"]: p for p in si_raw["pages"]}
print("SI entries:", len(si), "local pages:", len(res))
print("local not in SI:", len(set(res) - set(si)))
print("SI not local:", len(set(si) - set(res)))
print("SI desc len min/avg/max:", min(len(p.get("description","")) for p in si_raw["pages"]),
      round(sum(len(p.get("description","")) for p in si_raw["pages"])/len(si_raw["pages"]),1),
      max(len(p.get("description","")) for p in si_raw["pages"]))
print("SI entries with keywords:", sum(1 for p in si_raw["pages"] if p.get("keywords")))
print("SI entries with body_keywords:", sum(1 for p in si_raw["pages"] if p.get("body_keywords")))
match = sum(1 for s, r in res.items() if s in si and si[s].get("description") == r.get("desc"))
print("SI desc == live desc:", match, "of", sum(1 for s in res if s in si))
mism = [(s, len(si[s].get("description","")), res[s].get("desc_len")) for s in res if s in si and si[s].get("description") != res[s].get("desc")]
print("desc mismatches:", len(mism), mism[:5])
tm = [(s, si[s].get("title","")[:60], res[s].get("title","")[:60]) for s in res if s in si and si[s].get("title") != res[s].get("title")]
print("title mismatches:", len(tm), tm[:5])

print("\n=== first 10 local-not-SI slugs ===")
print(sorted(set(res) - set(si))[:10])
print("=== last 10 local-not-SI slugs ===")
print(sorted(set(res) - set(si))[-10:])
