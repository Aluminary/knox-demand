import csv
from collections import Counter, defaultdict

rows = list(csv.DictReader(open('final_report.tsv'), delimiter='\t'))
rows.sort(key=lambda r: r['slug'])

# Issue breakdown
issue_counter = Counter()
pages_by_issue = defaultdict(list)
for r in rows:
    if r['status'].startswith('ISSUES:'):
        issues = r['status'].split(';')[1:]  # after 'ISSUES:'
        for i in issues:
            issue_counter[i]+=1
            pages_by_issue[i].append(r['slug'])

print('--- Issue counts ---')
for k,v in sorted(issue_counter.items()):
    print(f'  {k}: {v}')

# pages with NO canonical = every page
print('--- Summary ---')
print(f'  Total pages: {len(rows)}')
print(f'  All HTTP 200: {sum(1 for r in rows if r["http"]=="200")}')
print(f'  All H1: {sum(1 for r in rows if r["h1"])}')
print(f'  All schema present: {sum(1 for r in rows if r["schema_valid"]==True)}')
print(f'  Schema invalid: {sum(1 for r in rows if r["schema_valid"]==False)}')
print(f'  Plain meta description: {sum(1 for r in rows if r["meta_desc"])}')
print(f'  Missing plain meta description: {sum(1 for r in rows if not r["meta_desc"])}')
print(f'  All missing canonical: {sum(1 for r in rows if r["status"].startswith("ISSUES:NO_CANNONICAL"))}')

# sorted list of issue pages
print('--- Issue pages (sorted) ---')
for r in rows:
    if r['status'].startswith('ISSUES:'):
        print(r['slug'], '|', r['status'])
