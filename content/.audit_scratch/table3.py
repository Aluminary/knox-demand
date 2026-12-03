import json
res = json.load(open('.audit_scratch/results.json'))
with200 = [r for r in res if r['status']==200]
lines = []
for r in with200:
    t = (r.get('title') or '')[:55].replace('\n',' ')
    h = (r.get('h1') or '')[:55].replace('\n',' ')
    issues = []
    if not r.get('meta_desc'): issues.append('meta-missing')
    if r['schema_count']==0: issues.append('no-schema')
    if 'https://https://' in json.dumps(r.get('schema') or {}): issues.append('schema-bad')
    status = ';'.join(issues) if issues else 'OK'
    lines.append(f"{r['slug']} | 200 | {t} | {h} | {'MISSING' if not r.get('meta_desc') else 'OK'} | {'BAD' if 'schema-bad' in issues else ('NONE' if r['schema_count']==0 else 'OK')} | {status}")
open('.audit_scratch/table.txt','w').write('\n'.join(lines))
from collections import Counter
print(Counter(l.split(' | ')[-1] for l in lines))
print()
# full list of pages w/ any issue
issues_set = [l.split(' | ')[0] for l in lines if l.split(' | ')[-1] != 'OK']
print("total pages with any issue:", len(issues_set))
