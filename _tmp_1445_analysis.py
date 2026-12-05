import csv, json, collections, re
rows = list(csv.DictReader(open('_audit_2026-12-04_1445.csv', encoding='utf-8')))
print('rows:', len(rows))
print('HTTP:', collections.Counter(r['HTTP'] for r in rows))
print('Status PASS:', sum(1 for r in rows if r['Status'] == 'PASS'))
print('Status ISSUES:', sum(1 for r in rows if r['Status'] != 'PASS'))
print('Meta:', collections.Counter('OK' if r['Meta'].startswith('OK') else r['Meta'] for r in rows))
print('H1 counts:', collections.Counter(r['H1Count'] for r in rows))
print('Schema types:')
for k, v in collections.Counter(r['Schema'].split(' (')[0] for r in rows).most_common():
    print(' ', repr(k), v)
print('Redirects:', collections.Counter(r['Redirects'] for r in rows))
print('Initial != Final:', [(r['Page'], r['Initial'], r['FinalURL'][-60:]) for r in rows if r['Initial'] != r['HTTP']][:10])
print('No redirect:', [(r['Page'], r['HTTP']) for r in rows if r['Redirects'] == '0'])
print('Soft404:', [(r['Page'], r['HTTP']) for r in rows if r['Soft404'] == 'YES'])
print('No canonical:', sum(1 for r in rows if not r['Canonical']))
print('XRobots noindex:', sum(1 for r in rows if 'noindex' in (r['XRobots'] or '').lower()))
print('\n== FLAGGED ==')
for r in rows:
    if r['Status'] != 'PASS':
        print('|', r['Page'], '|', r['HTTP'], '|', (r['Title'] or '')[:70], '|', (r['H1'] or '')[:50], '|', r['Meta'], '|', r['Schema'], '|', r['Status'])
print('\n== META LENGTHS (OK) ==')
lens = [int(r['MetaLen']) for r in rows if r['Meta'].startswith('OK')]
print('n=', len(lens), 'min=', min(lens), 'max=', max(lens), 'median=', sorted(lens)[len(lens)//2])
print('<80:', sum(1 for x in lens if x < 80), '80-119:', sum(1 for x in lens if 80 <= x < 120), '120-159:', sum(1 for x in lens if 120 <= x < 160), '>=160:', sum(1 for x in lens if x >= 160))
print('\n== TITLE LENGTHS ==')
tl = [int(r['TitleLen']) for r in rows]
print('n=', len(tl), 'min=', min(tl), 'max=', max(tl), 'median=', sorted(tl)[len(tl)//2])
print('<50:', sum(1 for x in tl if x < 50), '50-60:', sum(1 for x in tl if 50 <= x <= 60), '>60:', sum(1 for x in tl if x > 60))
print('\n== BAD HOST PAGES ==')
print([r['Page'] for r in rows if 'BAD_JSONLD_URL' in r['Issues']])
print('\n== META BAD PAGES ==')
print([r['Page'] for r in rows if 'BAD_META_TAG' in r['Issues']])