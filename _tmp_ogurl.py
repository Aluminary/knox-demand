import csv
rows = list(csv.DictReader(open('_audit_2026-12-04_1445.csv', encoding='utf-8')))
print('ogurl non-empty:', sum(1 for r in rows if r['OGURL'].strip()))
for r in rows:
    if r['OGURL'].strip():
        print(r['Page'], r['OGURL'][:160])
print('canonical non-empty:', sum(1 for r in rows if r['Canonical'].strip()))