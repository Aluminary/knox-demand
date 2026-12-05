import csv
rows = list(csv.DictReader(open('SEO_AUDIT_2026-12-04_cron.csv', encoding='utf-8')))
fails = [r for r in rows if r['status'] != 'OK']
print('rows', len(rows), 'fails', len(fails))
for r in fails:
    if r['in_search_index'] == 'yes':
        print(f"{r['page']} | {r['http']} | {r['title'][:70]} | H1 {r['h1_count']} | meta {r['meta_len']} | {r['ld_types']} | bad {r['bad_host']} | {r['status']}")
print('\nnon-si fails:')
for r in fails:
    if r['in_search_index'] == 'no':
        print(f"{r['page']} | {r['http']} | {r['title'][:70]} | H1 {r['h1_count']} | meta {r['meta_len']} | {r['ld_types']} | bad {r['bad_host']} | {r['status']}")