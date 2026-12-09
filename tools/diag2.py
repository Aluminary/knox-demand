import csv, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
p = os.path.join(ROOT, 'tools', 'near_duplicate_merges.csv')
rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
print("rows:", len(rows))
r = rows[0]
print("keys:", list(r.keys()))
print("canonical repr:", repr(r['canonical']))
print("exists:", os.path.exists(os.path.join('content', r['canonical'].strip())))
print("exists raw:", os.path.exists(os.path.join('content', r['canonical'])))
print("content dir:", os.path.isdir('content'))