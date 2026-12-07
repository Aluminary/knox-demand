import json, os, re
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
rows = [json.loads(l) for l in open(os.path.join(HERE, 'live_results.jsonl'), encoding='utf-8') if l.strip()]
print('pages:', len(rows))
print('errors:', sum(1 for r in rows if 'error' in r))
print('status:', Counter(r.get('status') for r in rows if 'status' in r))
print('final url != index (redirect):', sum(1 for r in rows if 'final_url' in r and not r['final_url'].rstrip('/').endswith(r['slug'].rstrip('/'))))
print('title missing:', sum(1 for r in rows if not r.get('title')))
print('title dup groups:', len([t for t, n in Counter(r.get('title','') for r in rows if r.get('title')).items() if n > 1]))
print('title <50:', sum(1 for r in rows if len(r.get('title','')) < 50))
print('title 50-60:', sum(1 for r in rows if 50 <= len(r.get('title','')) <= 60))
print('title >60:', sum(1 for r in rows if len(r.get('title','')) > 60))
print('meta missing:', sum(1 for r in rows if not r.get('meta_desc')))
print('meta 150-160:', sum(1 for r in rows if r.get('meta_desc') and 150 <= len(r['meta_desc']) <= 160))
print('meta <150:', sum(1 for r in rows if r.get('meta_desc') and len(r['meta_desc']) < 150))
print('meta >160:', sum(1 for r in rows if r.get('meta_desc') and len(r['meta_desc']) > 160))
print('h1 missing:', sum(1 for r in rows if not r.get('h1')))
print('h1 dup groups:', len([t for t, n in Counter(r['h1'][0] for r in rows if r.get('h1')).items() if n > 1]))
print('ld missing:', sum(1 for r in rows if r.get('ld_count', 0) == 0))
print('ld invalid json:', sum(1 for r in rows if r.get('ld_invalid', 0) > 0))
print('ld bad url:', sum(1 for r in rows if r.get('ld_bad_url')))
print('breadcrumb:', sum(1 for r in rows if r.get('breadcrumb')))
print('empty faq:', sum(1 for r in rows if r.get('faq_q') == 0))
print('faq with q:', sum(1 for r in rows if r.get('faq_q') and r['faq_q'] > 0))
print('article no img:', sum(1 for r in rows if 'Article' in (r.get('ld_types') or []) and not r.get('article_img')))
print('article no date:', sum(1 for r in rows if 'Article' in (r.get('ld_types') or []) and not r.get('article_date')))
print('ld types:', Counter(tuple(r.get('ld_types') or []) for r in rows).most_common(15))
print('\nnon-200:')
for r in rows:
    if r.get('status') != 200:
        print(' ', r['slug'], r.get('status'), r.get('error', ''))
print('\nmissing meta:')
for r in rows:
    if not r.get('meta_desc'):
        print(' ', r['slug'], '|', r.get('title')[:70])
print('\nmissing h1:')
for r in rows:
    if not r.get('h1'):
        print(' ', r['slug'])
print('\nld bad url:')
for r in rows:
    if r.get('ld_bad_url'):
        print(' ', r['slug'], r.get('ld_types'))
print('\nempty faq:')
for r in rows:
    if r.get('faq_q') == 0:
        print(' ', r['slug'], r.get('ld_types'))