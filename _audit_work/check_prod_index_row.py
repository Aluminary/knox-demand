import csv
rows = list(csv.DictReader(open('_audit_work/prod_crawl.csv', encoding='utf-8')))
for r in rows:
    if r['slug'] in ('index.html', 'page01-afford.html'):
        print(r['slug'], '|', repr(r['title']), '|', repr(r['meta'][:120]), '|', repr(r['h1'][:120]), '| canon:', repr(r['canonical']), '| ld:', r['ld_types'])
