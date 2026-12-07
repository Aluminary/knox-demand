import csv, collections
rows=list(csv.DictReader(open("_audit_5cd66aa1_20261206_full.csv",encoding="utf-8-sig")))
metas=collections.Counter(r["meta"] for r in rows if r["meta"])
print("unique metas", len(metas), "of", len(rows))
print("pages with duplicate meta", sum(1 for m,c in metas.items() if c>1))
print("top duplicate metas:")
for m,c in metas.most_common(10):
    print(c, m[:100])
