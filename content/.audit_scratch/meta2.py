import json
res = json.load(open('.audit_scratch/results.json'))
with200 = [r for r in res if r['status']==200]
miss = [r for r in with200 if not r.get('meta_desc')]
print("count via not:", len(miss))
# check the actual meta_desc values
for r in with200:
    if not r.get('meta_desc'):
        print(repr(r['meta_desc']), '|', r['slug'])
print()
# check that 15 again using '' empty string
miss2 = [r for r in with200 if r.get('meta_desc') in ('', None)]
print("count empty/None:", len(miss2))
