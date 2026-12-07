import json, collections, re

res = json.load(open('_audit/seo_audit_full.json'))
ok = [r for r in res if r.get('status') == 200]
def L(s): return len(s or '')

print('pages:', len(ok))
print('title len <50:', sum(1 for r in ok if L(r['title']) < 50))
print('title len 50-60:', sum(1 for r in ok if 50 <= L(r['title']) <= 60))
print('title len >60:', sum(1 for r in ok if L(r['title']) > 60))
print('title >60 sample:', [(r['slug'], L(r['title'])) for r in ok if L(r['title']) > 60])
print('desc missing:', sum(1 for r in ok if not r['desc']))
print('desc 0-119:', sum(1 for r in ok if 0 <= L(r['desc']) < 150))
print('desc 150-160:', sum(1 for r in ok if 150 <= L(r['desc']) <= 160))
print('desc >160:', sum(1 for r in ok if L(r['desc']) > 160))

titles = collections.Counter(r['title'] for r in ok)
print('\nduplicate title groups:', sum(1 for c in titles.values() if c > 1))
print('pages in dup groups:', sum(c for c in titles.values() if c > 1))
print('top 15:')
for t, c in titles.most_common(15):
    print(f'  {c:3d}  {t[:90]}')

print('\nmalformed schema pages:')
for r in ok:
    if r.get('malformed_schema'):
        print(' ', r['slug'], r['schema_types'], 'faq_q=', r.get('faq_questions'))

print('\nFAQ pages with 0 questions:')
for r in ok:
    if 'FAQPage' in r['schema_types'] and r.get('faq_questions', 0) == 0:
        print(' ', r['slug'], 'blocks=', r.get('schema_blocks'))

print('\nArticle field coverage among pages with Article:')
arts = [r for r in ok if 'Article' in r['schema_types']]
print(' article pages:', len(arts))
for k in ['headline', 'image', 'datePublished', 'author', 'publisher', 'mainEntityOfPage']:
    print(' ', k, sum(1 for r in arts if any(f[k] for f in r.get('article_fields', []))))

print('\nSchema type counts:', collections.Counter(t for r in ok for t in r['schema_types']))
print('pages with Article+Organization:', [r['slug'] for r in ok if set(r['schema_types']) == {'Article', 'Organization'}])