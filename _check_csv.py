import csv, os

p = '_audit_2026-12-04_1400.csv'
print('exists', os.path.exists(p), 'size', os.path.getsize(p) if os.path.exists(p) else 0)
if os.path.exists(p):
    with open(p, encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    print('rows', len(rows))
    print('cols', list(rows[0].keys()) if rows else None)
    print('first', rows[0] if rows else None)
    print('last', rows[-1] if rows else None)