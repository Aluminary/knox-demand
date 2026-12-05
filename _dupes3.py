import json, collections

res = json.load(open("_audit_seo2_full.json"))
by_md5 = collections.defaultdict(list)
for r in res:
    by_md5[r.get("md5")].append(r["slug"])

dups = {h: v for h, v in by_md5.items() if len(v) > 1}
pages_in_dupes = sum(len(v) for v in dups.values())
print("exact duplicate body groups:", len(dups))
print("pages involved:", pages_in_dupes, "of", len(res))
print("largest groups:", sorted((len(v) for v in dups.values()), reverse=True)[:10])
for h, v in sorted(dups.items(), key=lambda x: -len(x[1]))[:5]:
    print("\n", len(v), v[:6])

titles = collections.defaultdict(list)
for r in res:
    titles[r["title"]].append(r["slug"])
td = {t: v for t, v in titles.items() if len(v) > 1}
print("\nduplicate title groups:", len(td), "pages involved:", sum(len(v) for v in td.values()))
for t, v in sorted(td.items(), key=lambda x: -len(x[1]))[:8]:
    print(" ", len(v), repr(t[:55]), v[:4])

metas = collections.defaultdict(list)
for r in res:
    metas[r["meta"]].append(r["slug"])
md = {m: v for m, v in metas.items() if len(v) > 1 and m}
print("\nduplicate meta groups:", len(md), "pages involved:", sum(len(v) for v in md.values()))