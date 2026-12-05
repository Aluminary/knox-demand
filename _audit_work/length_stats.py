import csv
for f in ['_audit_work/live_crawl.csv', '_audit_work/prod_crawl.csv']:
    rows = list(csv.DictReader(open(f, encoding='utf-8')))
    tl = [len(r['title']) for r in rows]
    ml = [len(r['meta']) for r in rows if r['meta']]
    print(f)
    print(' titles <50:', sum(1 for x in tl if x < 50), '50-60:', sum(1 for x in tl if 50 <= x <= 60), '>60:', sum(1 for x in tl if x > 60))
    print(' meta <150:', sum(1 for x in ml if x < 150), '150-160:', sum(1 for x in ml if 150 <= x <= 160), '>160:', sum(1 for x in ml if x > 160))
