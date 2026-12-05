import csv, json
from collections import Counter, defaultdict

rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idxslugs = {p['slug'] for p in idx}
home_title = 'Knox Demand | Every Homeowner Question, Answered'

real = [r for r in rows if r['slug'] in idxslugs]
soft = [r for r in rows if r['slug'] not in idxslugs and r['title'] == home_title]
other = [r for r in rows if r['slug'] not in idxslugs and r['title'] != home_title]

print('total urls:', len(rows))
print('indexed:', len(real))
print('soft-404 homepage copies:', len(soft))
print('other non-indexed:', len(other), [r['slug'] for r in other])

# duplicate title groups among indexed
c = Counter(r['title'] for r in real)
dups = {t: n for t, n in c.items() if n > 1 and t != home_title}
dup_pages = sum(dups.values())
print('\ndup title groups:', len(dups), 'pages involved:', dup_pages, 'unique-title pages:', len(real) - dup_pages)
print('top groups:', sorted(dups.items(), key=lambda x: -x[1])[:6])

# meta issues
no_meta = [r for r in real if r['meta_len'] == '0']
print('\nmissing meta:', len(no_meta), [r['slug'] for r in no_meta])
print('meta len min/max:', min(int(r['meta_len']) for r in real if r['meta_len']), max(int(r['meta_len']) for r in real if r['meta_len']))

# h1
print('missing h1 indexed:', [r['slug'] for r in real if r['h1_count'] == '0'])

# ld
bad = [r for r in real if r['ld_bad_url'] not in ('0', '')]
print('bad ld url indexed:', len(bad), [r['slug'] for r in bad])
print('ld invalid:', [r['slug'] for r in rows if r['ld_bad'] not in ('0', '')])
print('ld types:', Counter(t for r in real for t in r['ld_types'].split(';') if t))

# canonical
print('missing canonical:', sum(1 for r in rows if r['canonical'] == ''), '/', len(rows))

# schema block count
print('ld blocks:', Counter(r['ld_ok'] for r in real))

# title length
tl = [len(r['title']) for r in real]
print('title len min/max:', min(tl), max(tl))

# statuses per page for report
def status(r):
    if r['slug'] not in idxslugs:
        return 'soft-404 (homepage)' if r['title'] == home_title else 'not indexed'
    s = []
    if r['meta_len'] == '0': s.append('no meta')
    if r['h1_count'] == '0': s.append('no H1')
    if r['ld_bad_url'] not in ('0', ''): s.append('bad LD url')
    if r['ld_bad'] not in ('0', ''): s.append('invalid LD')
    if r['canonical'] == '': s.append('no canonical')
    return '; '.join(s) if s else 'OK'

out = []
for r in rows:
    out.append((r['slug'], r['status'], r['title'][:90], r['h1'][:80], r['meta'][:100],
               r['ld_types'] or 'none', status(r), r['in_local_index']))
with open('_audit_work/audit_report.md', 'w', encoding='utf-8') as f:
    f.write('| Page | HTTP | Title | H1 | Meta | Schema | Status |\n|---|---|---|---|---|---|---|\n')
    for slug, code, title, h1, meta, ld, st, idxflag in out:
        def esc(x): return (x or '').replace('|', '\\|').replace('\n', ' ')
        f.write(f"| {slug} | {code} | {esc(title)} | {esc(h1)} | {esc(meta[:120] or '—')} | {esc(ld) or '—'} | {esc(st)} |\n")
print('\nwrote _audit_work/audit_report.md rows:', len(out))
print('\nstatus counts:', Counter(s for *_, s, _ in [(o[0], o[1], o[2], o[3], o[4], o[5], o[6], o[7]) for o in out]))
