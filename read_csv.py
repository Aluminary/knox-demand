import csv, sys
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else 'audit_output.csv'
rows = list(csv.reader(open(path, encoding='utf-8')))
print('header:', rows[0])
print('total rows:', len(rows) - 1)
c = Counter(r[1] for r in rows[1:])
print('http codes:', dict(c))
