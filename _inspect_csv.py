import csv, collections
rows=list(csv.DictReader(open('_audit_5cd66aa1_20261206.csv',encoding='utf-8-sig')))
print("rows",len(rows))
bad=[r for r in rows if r['status']!='OK']
print("bad",len(bad))
c=collections.Counter()
for r in bad:
    for i in r['issues'].split('; '): c[i]+=1
print(c)
print("--- non-OK ---")
for r in bad[:80]:
    print(r['path'], r['http'], '|', r['status'][:220])
