import csv, json, re
from collections import Counter

rows = list(csv.DictReader(open('audit_output.csv', newline='', encoding='utf-8')))

# title length (50-60 target)
len_t = [len((r['title'] or '').strip()) for r in rows]
print('TITLE lengths: min', min(len_t), 'max', max(len_t), 'avg', round(sum(len_t)/len(len_t),1))
print('titles <50:', sum(1 for l in len_t if l < 50), ' >60:', sum(1 for l in len_t if l > 60))

# meta length (150-160 target)
len_m = [len((r['meta'] or '').strip()) for r in rows if (r.get('meta') or '').strip()]
print('META length (non-empty only): min', min(len_m), 'max', max(len_m), 'avg', round(sum(len_m)/len(len_m),1))
print('meta <150:', sum(1 for l in len_m if l < 150), ' >165:', sum(1 for l in len_m if l > 165))

# duplicates
titles = [(r['slug'], (r['title'] or '').strip()) for r in rows]
dups = [t for t,c in Counter([x[1] for x in titles]).items() if c>1]
print('duplicate titles count:', len(dups), dups[:5])
