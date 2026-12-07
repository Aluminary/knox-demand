import csv, json, collections, os

live = list(csv.DictReader(open('audit_5cd66aa1_full.csv', newline='', encoding='utf-8-sig')))

# live search index slugs
import urllib.request
req = urllib.request.Request('https://5cd66aa1.knox-demand.pages.dev/search-index.json', headers={'User-Agent':'Mozilla/5.0'})
si = json.loads(urllib.request.urlopen(req, timeout=30).read())['pages']
si_slugs = {p.get('slug') for p in si}

# duplicate groups
byhash = collections.defaultdict(list)
for r in live:
    byhash[r.get('sha')].append(r['slug'])
dupmap = {}
for h, slugs in byhash.items():
    if len(slugs) > 1:
        for s in slugs:
            dupmap[s] = len(slugs)

GENERIC = {'about.html','browse.html','contact.html','glossary.html','page08-electrical.html',
           'page27_hvac-boiler-repair.html','page500-story-home-journey.html',
           'page501-story-home-fixes-planting.html','privacy.html','terms.html'}

rows = []
for r in live:
    slug = r['slug']
    flags = []
    if r['http'] != '200' or r['final_http'] != '200':
        flags.append('non-200')
    if slug != 'index.html' and r.get('title','').startswith('Knox Demand | Every Homeowner Question'):
        flags.append('homepage-fallback')
    if r.get('h1n') == '0':
        flags.append('no-h1')
    if int(r.get('tlen') or 0) < 50:
        flags.append('short-title')
    if int(r.get('tlen') or 0) > 60:
        flags.append('long-title')
    if int(r.get('dlen') or 0) < 150:
        flags.append('short-meta')
    if int(r.get('dlen') or 0) > 160:
        flags.append('long-meta')
    if not r.get('canon'):
        flags.append('no-canonical')
    if r.get('ld_bad') and int(r['ld_bad']) > 0:
        flags.append('invalid-jsonld')
    if r.get('ld_count') in ('0', ''):
        flags.append('no-schema')
    if slug not in si_slugs:
        flags.append('missing-search-index')
    if slug in dupmap:
        flags.append(f'duplicate-body x{dupmap[slug]}')
    if not flags:
        flags.append('none')
    if 'homepage-fallback' in flags or 'no-h1' in flags or 'non-200' in flags or 'invalid-jsonld' in flags or 'no-schema' in flags:
        status = 'FAIL'
    elif len(flags) == 1:
        status = 'OK'
    else:
        status = 'WARN'
    h1v = r.get('h1n', '0')
    if h1v == '0':
        h1col = '0 (none)'
    elif h1v == '1' and (slug in GENERIC or r.get('title','').startswith('Knox Demand | Every Homeowner Question')):
        h1col = '1 (homepage H1)'
    elif h1v == '1':
        h1col = '1: ' + (r.get('h1','')[:80])
    else:
        h1col = f'{h1v}: {r.get("h1","")[:80]}'
    rows.append({
        'Page': slug,
        'HTTP': r.get('http', ''),
        'Title': r.get('title', ''),
        'H1': h1col,
        'Meta': f"{r.get('dlen',0)} chars" if r.get('dlen') else 'MISSING',
        'Schema': (f"OK: {r.get('ld_types','')}" if int(r.get('ld_ok') or 0) > 0 and not int(r.get('ld_bad') or 0) else ('MISSING' if int(r.get('ld_count') or 0) == 0 else 'INVALID')),
        'Status': status,
        'SearchIndex': 'yes' if slug in si_slugs else 'NO',
        'Flags': '; '.join(flags),
    })

with open('audit_report_5cd66aa1.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=['Page','HTTP','Title','H1','Meta','Schema','Status','SearchIndex','Flags'])
    w.writeheader()
    w.writerows(rows)

print('rows:', len(rows))
print('status:', collections.Counter(r['Status'] for r in rows))
print('search-index NO:', sum(1 for r in rows if r['SearchIndex'] == 'NO'))
print('\nFAIL rows:')
for r in rows:
    if r['Status'] == 'FAIL':
        print(r['Page'], '|', r['HTTP'], '|', r['Title'][:60], '| H1', r['H1'][:40], '|', r['Meta'], '|', r['Schema'], '|', r['Flags'])
print('\nNO SI rows:')
for r in rows:
    if r['SearchIndex'] == 'NO':
        print(r['Page'], '|', r['Status'], '|', r['Flags'])
