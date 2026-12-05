import json, csv, urllib.request, re
from html.parser import HTMLParser

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))

def get(path):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.read().decode('utf-8', 'ignore')
    except Exception as e:
        return None, repr(e)

print('=== about / glossary / search / page08 bodies ===')
for slug in ['about.html', 'glossary.html', 'search.html', 'page08-electrical.html', 'page100_appliances-appliance-repairs-near-me.html']:
    st, body = get('/' + slug)
    m = re.search(r'<title[^>]*>(.*?)</title>', body, re.S | re.I)
    print(f'{slug}: {st} title={" ".join(m.group(1).split())[:70] if m else None} bytes={len(body)}')

print('\n=== 17 indexed pages with malformed JSON-LD URL ===')
bad = [r for r in rows if r['in_local_index'] == 'yes' and r['ld_bad_url'] not in ('0', '')]
for r in bad:
    print(r['slug'], '| ld_bad_url=', r['ld_bad_url'], '|', r['title'][:60])

print('\n=== example JSON-LD from page09 (bad) ===')
st, body = get('/page09-hvac-system')
m = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', body, re.S | re.I)
print('blocks:', len(m))
for b in m[:1]:
    print(' '.join(b.split())[:600])

print('\n=== example JSON-LD from a good page ===')
st, body = get('/page04-hvac-filter')
m = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', body, re.S | re.I)
print('blocks:', len(m))
for b in m[:1]:
    print(' '.join(b.split())[:500])
