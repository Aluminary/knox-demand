import json
d = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
for p in ['page01-afford.html', 'page23_hvac-furnace-repair.html', 'search.html', 'index.html']:
    r = d.get(p, {})
    print('====', p)
    print('status', r.get('http'), 'error', r.get('error'))
    print('final', r.get('final_url'), 'redirects', r.get('redirects'))
    print('headers', {k: r.get('headers', {}).get(k) for k in ['content-type', 'x-robots-tag']})

import requests
try:
    r = requests.get('https://5cd66aa1.knox-demand.pages.dev/page01-afford.html', headers={'User-Agent':'Mozilla/5.0'}, timeout=20, allow_redirects=True)
    print('requests direct:', r.status_code, len(r.text))
except Exception as e:
    print('requests direct error:', repr(e))