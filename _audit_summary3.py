import json, re, collections
R = json.load(open('audit_cron_full.json'))
print('total', len(R))
print('http counts', collections.Counter(r.get('http') for r in R))
print('status prefixes', collections.Counter(r.get('status','').split(':')[0] for r in R))
print('issue counts')
c = collections.Counter()
for r in R:
    for i in re.split(r'; ', r.get('issues','')):
        if i: c[i] += 1
for k,v in c.most_common(): print(f'  {v:4d}  {k}')
print('\nby prefix (slug up to _ or page number):')
def grp(s):
    s = s.split(' [')[0]
    m = re.match(r'(page\d+)', s)
    return m.group(1) if m else s
print(collections.Counter(grp(r['slug']) for r in R if r.get('status')!='OK'))
print('\nld types sample for a schema-warn page:')
for r in R:
    if r.get('status')=='WARN: schema':
        print(r['slug'], r['ld_blocks'], r['ld_types'], r['title'][:50]); break
print('\nld types counts')
print(collections.Counter(tuple(r.get('ld_types',[])) for r in R).most_common(10))
print('\nbadhost pages count', sum(1 for r in R if r.get('bad_host')))
print('no meta pages', sum(1 for r in R if r.get('meta_len')==0))
print('no h1 pages', sum(1 for r in R if r.get('h1_count')==0))
print('h1 count distribution', collections.Counter(r.get('h1_count') for r in R))
print('title len min/max', min(r.get('title_len',0) for r in R), max(r.get('title_len',0) for r in R))
print('meta len min/max', min(r.get('meta_len',0) for r in R), max(r.get('meta_len',0) for r in R))
print('ld blocks dist', collections.Counter(r.get('ld_blocks') for r in R))
print('zero ld', sum(1 for r in R if r.get('ld_blocks')==0))
tc = collections.Counter(r.get('title') for r in R if r.get('title'))
print('duplicate titles', [(t[:60],n) for t,n in tc.items() if n>1][:20])
hc = collections.Counter(r.get('h1') for r in R if r.get('h1'))
print('duplicate h1', [(t[:60],n) for t,n in hc.items() if n>1][:20])