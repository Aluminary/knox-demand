import csv, json, os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = r'C:\Users\Nathans first comput\knox'
BASE = 'https://5cd66aa1.knox-demand.pages.dev'

rows = [json.loads(l) for l in open(os.path.join(HERE, 'live_results.jsonl'), encoding='utf-8') if l.strip()]
initial = {p['slug']: p for p in json.load(open(os.path.join(HERE, 'live_html_initial.json'), encoding='utf-8'))}
index_pages = json.load(open(os.path.join(HERE, 'live_si.json'), encoding='utf-8'))['pages']
extras = json.load(open(os.path.join(HERE, 'extras_all.json'), encoding='utf-8'))
by_slug = {r['slug']: r for r in rows}

titles = Counter(r.get('title', '') for r in rows)
h1s = Counter((r.get('h1') or [''])[0] for r in rows)

def md_escape(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ')

def schema_info(r):
    types = r.get('ld_types') or []
    flags = []
    if r.get('ld_invalid', 0):
        flags.append('INVALID JSON')
    if r.get('ld_bad_url'):
        flags.append('BAD URL')
    if r.get('faq_q') == 0 and 'FAQPage' in types:
        flags.append('EMPTY FAQ')
    if 'Article' in types and not r.get('article_img'):
        flags.append('NO IMAGE')
    if 'Article' in types and not r.get('article_date'):
        flags.append('NO DATE')
    if not r.get('breadcrumb'):
        flags.append('NO BREADCRUMB')
    return '+'.join(types) if types else 'NONE', '; '.join(flags)

def meta_status(r):
    m = r.get('meta_desc')
    if not m:
        return 'MISSING'
    n = len(m)
    if n < 150:
        return 'SHORT'
    if n <= 160:
        return 'OK'
    return 'LONG'

def page_status(r, tdup, hdup):
    fails, warns = [], []
    if not r.get('title'):
        fails.append('NO TITLE')
    if tdup > 1:
        fails.append('DUPLICATE TITLE')
    if not r.get('h1'):
        fails.append('NO H1')
    if hdup > 1 and tdup <= 1:
        warns.append('DUPLICATE H1')
    if not r.get('meta_desc'):
        fails.append('NO META')
    elif len(r['meta_desc']) < 150:
        warns.append('META <150')
    elif len(r['meta_desc']) > 160:
        warns.append('META >160')
    if r.get('ld_count', 0) == 0 or r.get('ld_invalid', 0) > 0:
        fails.append('NO/INVALID SCHEMA')
    if r.get('ld_bad_url'):
        warns.append('SCHEMA BAD URL')
    if r.get('faq_q') == 0 and 'FAQPage' in (r.get('ld_types') or []):
        fails.append('EMPTY FAQ')
    if r.get('status') != 200:
        fails.append('HTTP')
    if fails:
        return 'FAIL', fails + warns
    if warns:
        return 'WARN', warns
    return 'OK', []

# Build per-page rows
out = []
for r in rows:
    slug = r['slug']
    tdup = titles.get(r.get('title', ''), 0)
    hdup = h1s.get((r.get('h1') or [''])[0], 0)
    status, flags = page_status(r, tdup, hdup)
    types = r.get('ld_types') or []
    _, schema_flags = schema_info(r)
    schema_txt = '+'.join(types) if types else 'NONE'
    out.append({
        'page': slug,
        'http_clean': r.get('status'),
        'html_slug': initial.get(slug, {}).get('status'),
        'final_url': r.get('final_url'),
        'title': r.get('title'),
        'title_len': len(r.get('title') or ''),
        'title_dup_count': tdup,
        'h1': (r.get('h1') or [''])[0],
        'h1_count': r.get('h1_count'),
        'h1_dup_count': hdup,
        'meta': r.get('meta_desc') or '',
        'meta_len': len(r.get('meta_desc') or ''),
        'meta_status': meta_status(r),
        'schema_types': schema_txt,
        'schema_flags': schema_flags,
        'breadcrumb': 'yes' if r.get('breadcrumb') else 'no',
        'status': status,
        'flags': '; '.join(flags),
    })

# CSV
csv_path = os.path.join(HERE, 'search-index-audit-5cd66aa1.csv')
fields = ['page', 'http_clean', 'html_slug', 'final_url', 'title', 'title_len', 'title_dup_count',
         'h1', 'h1_count', 'h1_dup_count', 'meta', 'meta_len', 'meta_status', 'schema_types',
         'schema_flags', 'breadcrumb', 'status', 'flags']
with open(csv_path, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in sorted(out, key=lambda x: x['page']):
        w.writerow(r)
print('wrote', csv_path, len(out))

# Stats
print('status counts:', Counter(r['status'] for r in out))
print('meta status:', Counter(r['meta_status'] for r in out))
print('schema types:', Counter(r['schema_types'] for r in out))
print('schema flags:', Counter(r['schema_flags'] for r in out).most_common(10))
print('title dup groups:', len([t for t, n in titles.items() if n > 1]), 'pages:', sum(n for t, n in titles.items() if n > 1))
print('h1 dup groups:', len([t for t, n in h1s.items() if n > 1]), 'pages:', sum(n for t, n in h1s.items() if n > 1))
print('missing meta:', sum(1 for r in out if r['meta_status'] == 'MISSING'))
print('meta short:', sum(1 for r in out if r['meta_status'] == 'SHORT'))
print('meta ok:', sum(1 for r in out if r['meta_status'] == 'OK'))
print('bad url:', sum(1 for r in out if 'BAD URL' in r['schema_flags']))
print('empty faq:', sum(1 for r in out if 'EMPTY FAQ' in r['schema_flags']))
print('no breadcrumb:', sum(1 for r in out if r['breadcrumb'] == 'no'))
print('article no image:', sum(1 for r in out if 'NO IMAGE' in r['schema_flags']))
print('article no date:', sum(1 for r in out if 'NO DATE' in r['schema_flags']))

# Unique pages table data
uniq = [r for r in out if r['title_dup_count'] == 1]
print('\nunique pages:', len(uniq))
for r in sorted(uniq, key=lambda x: x['page']):
    print(f"{r['page']:40s} {r['status']:4s} title={r['title_len']:2d} meta={r['meta_len']:3d} {r['meta_status']:7s} schema={r['schema_types']:15s} flags={r['schema_flags'] or '-'}")

# Duplicate groups
groups = defaultdict(list)
for r in out:
    groups[r['title']].append(r)
dups = {t: rs for t, rs in groups.items() if len(rs) > 1}
print('\nduplicate groups:', len(dups), 'pages:', sum(len(v) for v in dups.values()))
print('group size distribution:', Counter(len(v) for v in dups.values()))
for t, rs in sorted(dups.items(), key=lambda x: -len(x[1])):
    r0 = rs[0]
    print(f"{len(rs):3d} | {t[:70]} | {r0['page']} | {r0['meta_len']} | {r0['schema_types']} | {r0['status']}")