import json

R = json.load(open('_audit_live_692.json'))
print('--- title mismatches:')
for r in R:
    if r['title'] != r.get('si_title'):
        print(r['slug'], '\n  live:', r['title'], '\n  si  :', r.get('si_title'))
print('\n--- meta mismatches (first 10):')
n = 0
for r in R:
    if r.get('meta') != r.get('si_desc'):
        n += 1
        if n <= 10:
            print(r['slug'], '\n  live:', (r.get('meta') or '')[:200], '\n  si  :', (r.get('si_desc') or '')[:200])
print('total meta mismatch', n)
print('\n--- missing meta pages:')
for r in R:
    if not r.get('meta'):
        print(r['slug'], '| title:', r['title'][:90], '| words', r.get('words'))
print('\n--- index.html record:')
for r in R:
    if r['slug'] == 'index.html':
        print(json.dumps(r, indent=1)[:2000])
print('\n--- sample generated page:')
for r in R:
    if r['slug'].startswith('page100_'):
        print(json.dumps({k: r[k] for k in ['slug','title','meta','h1','h1_count','ld_blocks','ld_valid','ld_types','words','size','canonical']}, indent=1))
        break
print('\n--- sample FAQPage page:')
for r in R:
    if 'FAQPage' in r.get('ld_types', []):
        print(r['slug'], r['title'], r['ld_types'], r.get('ld_blocks'))
        break
print('\n--- canonical sample / odd:')
for r in R[:5]:
    print(r['slug'], 'canon=', r.get('canonical')[:120] if r.get('canonical') else None)