import csv, collections
rows = list(csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8')))
titles = collections.defaultdict(list)
for r in rows:
    titles[r['title']].append(r['slug'])
unique = [(t, s[0]) for t, s in titles.items() if len(s) == 1]
print('unique-title pages:', len(unique))
for t, s in sorted(unique):
    print(f'  {s} | {t[:100]}')
