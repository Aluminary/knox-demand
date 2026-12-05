import json, os, re, ssl, urllib.request, concurrent.futures, collections

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()

def get(path, timeout=25):
    req = urllib.request.Request(BASE + '/' + path.lstrip('/'), headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return r.status, r.headers.get('content-type'), r.read()
    except Exception as e:
        return 'ERR', str(e), b''

def title_of(body):
    txt = body.decode('utf-8', 'replace')
    m = re.search(r'<title[^>]*>(.*?)</title>', txt, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

def meta_of(body):
    txt = body.decode('utf-8', 'replace')
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', txt, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

pages = json.load(open('search-index.json'))['pages']
in_idx = set(p['slug'] for p in pages)
print('--- special pages live vs index:')
for f in ['about.html', 'glossary.html', 'home.html', 'page08-electrical.html', 'page18-winterize.html', 'page19-bed-bug-bites.html', 'page19-garden-bed.html', 'page20-toddler-bed.html', 'page21-mattress.html']:
    code, ct, body = get(f)
    print(f, code, ct, len(body), 'in_si=', f in in_idx, 'title=', title_of(body)[:90])

print('\n--- sitemap.xml / robots.txt content:')
for f in ['sitemap.xml', 'robots.txt']:
    code, ct, body = get(f)
    txt = body.decode('utf-8', 'replace')
    print(f, code, ct, len(body), 'is_html=', txt.lstrip().lower().startswith('<!doctype html'), 'locs=', len(re.findall(r'<loc>', txt)))
    print('  head:', txt[:200].replace('\n', ' '))

print('\n--- local sitemap/robots files:')
for f in ['sitemap.xml', 'robots.txt']:
    txt = open(f, encoding='utf-8', errors='replace').read()
    print(f, 'len', len(txt), 'is_html=', txt.lstrip().lower().startswith('<!doctype html'), 'head=', txt[:120].replace('\n', ' '))

print('\n--- FAQPage pages:')
R = json.load(open('_audit_live_692.json'))
faq = [r for r in R if 'FAQPage' in r.get('ld_types', [])]
print(len(faq))
for r in faq:
    print(' ', r['slug'], '|', r['title'][:90], '| words', r.get('words'))

print('\n--- article schema sample:')
import html as H
code, ct, body = get('page100_appliances-appliance-repairs-near-me.html')
txt = body.decode('utf-8', 'replace')
blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', txt, re.S | re.I)
print(blocks[0][:1200] if blocks else 'none')