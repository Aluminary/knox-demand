import csv
rows = list(csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8')))
r = rows[1]
print('slug:', r['slug'])
print('h1_count:', repr(r['h1_count']))
print('h1:', repr(r['h1']))
print('title:', repr(r['title'][:80]))
print('meta:', repr(r['meta'][:80]))
print('ld_types:', r['ld_types'])
