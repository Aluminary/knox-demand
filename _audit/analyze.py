import json, collections, re
res = json.load(open('_audit/audit_results.json'))
ok = [r for r in res if r.get('status') == 200]

def L(s): return len(s or '')
titles = collections.Counter(r['title'] for r in ok)
print('pages:', len(ok))
print('title len: min/median/max', min(L(r['title']) for r in ok), sorted(L(r['title']) for r in ok)[len(ok)//2], max(L(r['title']) for r in ok))
print('desc len: min/median/max', min(L(r['desc']) for r in ok), sorted(L(r['desc']) for r in ok)[len(ok)//2], max(L(r['desc']) for r in ok))
print('title <50:', sum(1 for r in ok if L(r['title']) < 50), ' >60:', sum(1 for r in ok if L(r['title']) > 60))
print('desc <150:', sum(1 for r in ok if L(r['desc']) < 150), ' >160:', sum(1 for r in ok if L(r['desc']) > 160))
print('duplicate titles:', [(t, c) for t, c in titles.items() if c > 1][:10], 'n dup groups:', sum(1 for c in titles.values() if c > 1))
print('schema type counts:', collections.Counter(t for r in ok for t in r.get('schema_types', [])).most_common(15))
print('pages with 0 schema blocks:', sum(1 for r in ok if not r.get('schema_types')))
print('bytes: min/median/max', min(r['nbytes'] for r in ok), sorted(r['nbytes'] for r in ok)[len(ok)//2], max(r['nbytes'] for r in ok))
print('h1 empty-ish:', [r['slug'] for r in ok if not r['h1'] or len(r['h1']) < 3][:10])
print('missing desc slugs:', [r['slug'] for r in ok if not r['desc']])
print('og:title present:', sum(1 for r in ok if 'og:title' in r.get('og', {})), '/', len(ok))
print('distinct h1 count:', len(set(r['h1'] for r in ok)))