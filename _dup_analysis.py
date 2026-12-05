import json, collections, re
R = json.load(open('_audit_live_692.json'))
c = collections.Counter(r['title'] for r in R)
dup_groups = {t: n for t, n in c.items() if n > 1}
print('unique titles', len(c), 'dup groups', len(dup_groups), 'pages in dup groups', sum(dup_groups.values()))
print('pages with unique titles', len(R) - sum(dup_groups.values()))
# classify by slug pattern
def kind(slug):
    if slug == 'index.html': return 'index'
    if re.match(r'^page\d{2}-', slug): return '2digit'
    if re.match(r'^page\d{3}_', slug): return '3digit'
    return 'other'
for k in ['index', '2digit', '3digit', 'other']:
    rows = [r for r in R if kind(r['slug']) == k]
    d = sum(1 for r in rows if r['title'] in dup_groups)
    print(k, 'pages', len(rows), 'in dup groups', d, 'unique titles', len(set(r['title'] for r in rows)))
# are first 21 curated titles unique?
first21 = [r for r in R if re.match(r'^page(0[1-9]|1[0-9]|2[01])-', r['slug'])]
print('\nfirst21 pages', len(first21))
print('first21 in dup groups', sum(1 for r in first21 if r['title'] in dup_groups))
for r in first21:
    if r['title'] in dup_groups:
        print(' DUP', r['slug'], r['title'], dup_groups[r['title']])
# example pages for top duplicate groups
print('\nexamples for top 5 groups:')
for t, n in list(dup_groups.items())[:5]:
    ex = [r['slug'] for r in R if r['title'] == t][:5]
    print(n, t, ex)
# word counts
print('\nword count buckets')
import statistics
ws = [r['words'] for r in R]
print('min', min(ws), 'max', max(ws), 'median', statistics.median(ws), 'mean', round(statistics.mean(ws),1))
print('under 300 words', sum(1 for w in ws if w < 300))
print('300-499', sum(1 for w in ws if 300 <= w < 500))
print('500+', sum(1 for w in ws if w >= 500))