import json
res = json.load(open('.audit_scratch/results.json'))
with200 = [r for r in res if r['status']==200]
lines = []
for r in with200:
    t = (r.get('title') or '')[:55].replace('\n',' ')
    h = (r.get('h1') or '')[:55].replace('\n',' ')
    meta = 'OK' if r.get('meta_desc') else 'MISSING'
    sch = 'OK' if r['schema_count']>0 else 'NONE'
    status = 'OK'
    if not r.get('meta_desc'): status='WARN-meta'
    if r['schema_count']==0: status='WARN-schema'
    if 'https://https://' in json.dumps(r.get('schema') or {}): status='WARN-schema-bad'
    lines.append(f"{r['slug']} | 200 | {t} | {h} | {meta} | {sch} | {status}")
open('.audit_scratch/table.txt','w').write('\n'.join(lines))
print("rows:", len(lines))
# show statuses
from collections import Counter
print(Counter(l.split(' | ')[-1] for l in lines))
