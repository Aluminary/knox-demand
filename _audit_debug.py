import re, urllib.request, json, csv

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode('utf-8', errors='replace')

print('--- debug/utility pages ---')
for p in ['site-deployment', 'probe_live', 'home', 'live_home', 'about', 'glossary']:
    h = get('/' + p)
    text = re.sub(r'<script.*?</script>', ' ', h, flags=re.S | re.I)
    text = re.sub(r'<style.*?</style>', ' ', text, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    print(f'\n{p}: len={len(h)} textlen={len(text)}')
    print('  ', text[:400])
    for term in ['token', 'api_key', 'password', 'secret', 'deploy', 'cloudflare', 'worker']:
        if re.search(term, text, re.I):
            print('   TERM', term, '::', re.search(term + r'.{0,120}', text, re.I).group(0)[:200])

print('\n--- schema type for page01-17 ---')
rows = list(csv.DictReader(open('_audit_work/audit_report.csv', encoding='utf-8')))
for r in rows:
    m = re.match(r'page(\d+)-', r['page'])
    if m and 1 <= int(m.group(1)) <= 17:
        print(r['page'], '|', r['schema'][:80], '|', r['status'])