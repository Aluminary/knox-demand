import csv, json
rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = {p['slug'] for p in json.load(open('search-index.json', encoding='utf-8'))['pages']}
home = 'Knox Demand | Every Homeowner Question, Answered'
soft = [r for r in rows if r['slug'] not in idx and r['title'] == home]
print('soft total:', len(soft))
for r in soft[:8]:
    print(r['slug'], '|', r['status'], '|', r['title'][:50], '|', r['h1'][:40], '| meta', r['meta_len'], '|', r['ld_types'])
s = next(r for r in rows if r['slug'] == 'search.html')
print('\nsearch.html:', s['status'], '|', s['title'], '| h1 count', s['h1_count'], '| meta', s['meta_len'], '| ld', s['ld_types'], '| badurl', s['ld_bad_url'], '| final', s['final'])
