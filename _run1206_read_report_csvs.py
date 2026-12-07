import csv, os
for f in ['_audit_5cd66aa1_fresh_202612052345.csv', '_audit_apex_fresh_202612052345.csv']:
    print('='*20, f, os.path.exists(f))
    if not os.path.exists(f):
        continue
    rows = list(csv.DictReader(open(f, encoding='utf-8-sig')))
    print('rows', len(rows), 'cols', list(rows[0].keys()))
    ok = [r for r in rows if r.get('status') == 'OK']
    bad = [r for r in rows if r.get('status') != 'OK']
    print('OK', len(ok), 'BAD', len(bad))
    for r in bad[:80]:
        print(f"{r.get('path',''):<55} {r.get('http',''):>3} | {r.get('status','')}")
