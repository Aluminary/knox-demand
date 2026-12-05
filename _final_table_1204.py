import json, csv, re, urllib.request, hashlib
from collections import defaultdict, Counter

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
rows = json.load(open('_live_audit_1204_fresh.json'))
si = {e['slug'] for e in json.load(open('_live_si.json'))['pages']}

def clean(s):
    return re.sub(r'\s+', ' ', s or '').strip()

def meta_flag(r):
    m = r.get('meta_desc') or ''
    if not m: return 'MISSING'
    n = len(m)
    return f'{n} chars' + ('' if n >= 120 else ' (short)')

def schema_flag(r):
    types = ','.join(r.get('ld_types') or []) or 'NONE'
    if r.get('url_bugs'): types += ' [BAD URL]'
    if r.get('ld_invalid'): types += ' [INVALID JSON]'
    return types

def crit(r):
    issues = []
    if r['status'] != 200: issues.append('HTTP!=200')
    if not r.get('meta_desc'): issues.append('meta-missing')
    if r.get('h1_count') != 1: issues.append('h1-missing' if r.get('h1_count') == 0 else 'h1-multi')
    if r.get('url_bugs'): issues.append('schema-url')
    if not r['in_si']: issues.append('not-in-SI')
    if r.get('ld_invalid'): issues.append('ld-invalid')
    return '; '.join(issues)

out = []
for r in sorted(rows, key=lambda x: x['url']):
    out.append((r, crit(r)))

print('### CRITICAL PAGES')
for r, c in out:
    if c:
        print(f"| {r['url']} | {r['status']} | {clean(r.get('title'))[:90]} | {clean(r.get('h1'))[:70] or '—'} | {meta_flag(r)} | {schema_flag(r)} | {c} |")

print('\n### DUP GROUPS')
t = defaultdict(list)
for r in rows:
    t[clean(r.get('title'))].append(r['url'])
dups = sorted(((k, v) for k, v in t.items() if len(v) > 1), key=lambda x: -len(x[1]))
for k, v in dups[:12]:
    print(f"| {len(v)} | {clean(k)[:80]} | {', '.join(v[:3])}{' …' if len(v)>3 else ''} |")

print('\n### about/glossary vs index')
for f in ['index.html', 'about.html', 'glossary.html', 'search.html']:
    h = urllib.request.urlopen(urllib.request.Request(BASE + '/' + f, headers={'User-Agent': UA}), timeout=20).read()
    print(f, len(h), hashlib.md5(h).hexdigest()[:12])