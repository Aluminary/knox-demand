import csv, json, os, datetime

rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idxslugs = {p['slug'] for p in idx}
home = 'Knox Demand | Every Homeowner Question, Answered'
live_real = {r['slug'] for r in rows if r['slug'] in idxslugs or r['title'] != home}
content = {f for f in os.listdir('content') if f.endswith('.html')}
print('content:', len(content), 'live real:', len(live_real))
print('\ncontent but not live:')
for f in sorted(content - live_real):
    st = os.stat('content/' + f).st_mtime
    print(f'  {f:60} {datetime.datetime.fromtimestamp(st).strftime("%Y-%m-%d %H:%M")}')

print('\nroot not in content:', len({f for f in os.listdir(".") if f.endswith(".html")} - content))
print('root not in index:', len({f for f in os.listdir(".") if f.endswith(".html")} - idxslugs))
print('soft-404 count:', sum(1 for r in rows if r['slug'] not in idxslugs and r['title'] == home))
print('search.html indexed:', 'search.html' in idxslugs)
