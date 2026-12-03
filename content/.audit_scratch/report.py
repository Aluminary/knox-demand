import json
res = json.load(open('.audit_scratch/results.json'))
rows = {}
for r in res:
    if r['status']==200:
        t = r.get('title') or ''
        h = r.get('h1') or ''
        meta = 'MISSING' if not r.get('meta_desc') else 'OK'
        sch = 'BAD' if 'https://https://' in json.dumps(r.get('schema') or {}) else ('NONE' if r['schema_count']==0 else 'OK')
        iss = []
        if not r.get('meta_desc'): iss.append('META')
        if sch=='BAD': iss.append('SCHEMA')
        if iss:
            rows[r['slug']] = (t, h, meta, sch, ';'.join(iss))
print("ISSUE PAGES:", len(rows))
for slug,(t,h,meta,sch,iss) in sorted(rows.items()):
    print(f"{slug} | 200 | {t[:55]} | {h[:55]} | {meta} | {sch} | {iss}")
