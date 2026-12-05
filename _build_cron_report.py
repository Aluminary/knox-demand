import json, os, re, csv
R = json.load(open('audit_cron_full.json'))
T = json.load(open('audit_cron_text.json'))
D = json.load(open('content/search-index.json'))
si_raw = [p['slug'] for p in D['pages'] if p.get('slug')]
si = set(s[:-5] if s.endswith('.html') else s for s in si_raw)

# Build plain records, preferring content crawl (no ' [') and index.html -> index
plain = {}
for r in R:
    s = r.get('slug','')
    if ' [' in s:
        continue
    key = s[:-5] if s.endswith('.html') else s
    # prefer the non-index.html record? keep first
    if key not in plain:
        plain[key] = r
# add index.html record under index if missing
if 'index' not in plain:
    for r in R:
        if r.get('slug') == 'index.html':
            plain['index'] = r
            break

text = {}
for r in T:
    s = r['slug']
    text[s[:-5] if s.endswith('.html') else s] = r

files = sorted(f for f in os.listdir('content') if f.endswith('.html'))
rows = []
for f in files:
    if f.endswith('.html.html'):
        key = f[:-5]  # record used by the crawler for the double-extension filename
        url_path = f
    else:
        key = f[:-5] if f.endswith('.html') else f
        url_path = '' if key == 'index' else key
    r = plain.get(key)
    if r is None:
        r = plain.get(f)
    if r is None:
        continue
    t = text.get(key) or text.get(f)
    title = r.get('title','') or (t['title'] if t else '')
    meta_len = r.get('meta_len', 0)
    h1_count = r.get('h1_count', 0)
    ld_types = r.get('ld_types', [])
    bad = r.get('bad_host', 0)
    http = r.get('http', 0)
    issues = []
    if http != 200: issues.append(f'HTTP {http}')
    if meta_len == 0: issues.append('no meta')
    if bad: issues.append(f'bad JSON-LD host x{bad}')
    if h1_count != 1: issues.append(f'H1x{h1_count}')
    if not r.get('ld_valid'): issues.append('invalid JSON-LD')
    in_si = key in si
    if not in_si: issues.append('not in search index')
    rows.append({
        'page': f,
        'url': 'https://5cd66aa1.knox-demand.pages.dev/' + url_path,
        'http': http,
        'title': title,
        'h1_count': h1_count,
        'h1': r.get('h1',''),
        'meta_len': meta_len,
        'meta': r.get('meta','')[:160],
        'ld_types': ', '.join(ld_types) if ld_types else '',
        'ld_valid': r.get('ld_valid', False),
        'bad_host': bad,
        'words': t['words'] if t else '',
        'in_search_index': 'yes' if in_si else 'no',
        'status': 'OK' if not issues else 'FAIL: ' + '; '.join(issues),
        'issues': '; '.join(issues),
    })

rows.sort(key=lambda x: (x['status'] == 'OK', x['page']))
with open('SEO_AUDIT_2026-12-04_cron.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
print('rows', len(rows))
print('OK', sum(1 for r in rows if r['status'] == 'OK'))
print('FAIL', sum(1 for r in rows if r['status'] != 'OK'))
print('in_si', sum(1 for r in rows if r['in_search_index'] == 'yes'))
print('not_si', sum(1 for r in rows if r['in_search_index'] == 'no'))
print('\nFAILURES:')
for r in rows:
    if r['status'] != 'OK':
        print(f"{r['page']:60s} {r['http']} {r['meta_len']:3d} h1={r['h1_count']} bad={r['bad_host']:2d} si={r['in_search_index']:2s} | {r['status'][:120]}")