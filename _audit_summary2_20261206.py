import csv, collections
rows=list(csv.DictReader(open("_audit_5cd66aa1_20261206_full.csv",encoding="utf-8-sig")))
titles=[r["title"] for r in rows]
metas=[r["meta"] for r in rows if r["meta"]]
tl=[len(t) for t in titles]
ml=[len(m) for m in metas]
print("rows",len(rows))
print("title len min/max", min(tl), max(tl), "<50", sum(1 for x in tl if x<50), ">60", sum(1 for x in tl if x>60))
print("meta len min/max", min(ml), max(ml), "<50", sum(1 for x in ml if x<50), ">160", sum(1 for x in ml if x>160))
print("duplicate titles:", len(titles)-len(set(titles)))
dups=collections.Counter(titles)
print([ (t[:80],c) for t,c in dups.items() if c>1 ][:10])
print("duplicate H1s:", len(rows)-len(set(r["h1"] for r in rows if r["h1"])))
print("\nbad_host pages:", sum(1 for r in rows if int(r["bad_host"] or 0)>0))
print("soft 404 pages:", sum(1 for r in rows if "homepage body" in r["status"]))
print("missing SI:", sum(1 for r in rows if "missing from search-index.json" in r["status"]))
print("title differs SI:", sum(1 for r in rows if "title differs from search-index" in r["status"]))
print("\nOK pages by schema:")
print(collections.Counter(r["schema"] for r in rows if r["status"]=="OK"))
print("\nOK pages with title<50:", sum(1 for r in rows if r["status"]=="OK" and len(r["title"])<50))
print("OK pages with meta<50:", sum(1 for r in rows if r["status"]=="OK" and len(r["meta"])<50))
