import csv
rows = list(csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8')))
faq = [r['slug'] for r in rows if 'FAQPage' in r['ld_types']]
print('hash FAQPage pages:', len(faq))
print(faq)
print('\nFAQPage with meta:')
for r in rows:
    if 'FAQPage' in r['ld_types'] and r['meta']:
        print(' ', r['slug'], '|', r['meta'][:80])
print('\nArticle pages with bad url:')
for r in rows:
    if 'Article' in r['ld_types'] and r['ld_bad_url'] not in ('0', '0.0', ''):
        print(' ', r['slug'], '|', r['title'][:80])
