import csv, json, os
from collections import Counter

rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idxslugs = {p['slug'] for p in idx}
live_real = {r['slug'] for r in rows if r['slug'] in idxslugs or (r['title'] != 'Knox Demand | Every Homeowner Question, Answered' and r['slug'] != 'index.html')}
content = {f for f in os.listdir('content') if f.endswith('.html')}
print('content files:', len(content))
print('live real pages:', len(live_real))
print('in content but not live:', len(content - live_real))
for f in sorted(content - live_real)[:40]:
    print('  ', f)
print('\nin live but not content:', len(live_real - content))
for f in sorted(live_real - content)[:20]:
    print('  ', f)

print('\nroot html not in content:', len({f for f in os.listdir('.') if f.endswith('.html')} - content))
print('root html not in index:', len({f for f in os.listdir('.') if f.endswith('.html')} - idxslugs))
