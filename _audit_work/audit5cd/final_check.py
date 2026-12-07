import csv, os, shutil
from collections import Counter

CSV = r'_audit_work/audit5cd/search-index-audit-5cd66aa1.csv'
MD = r'_audit_work/audit5cd/SEO_AUDIT_2026-12-06_5cd66aa1_live.md'
rows = list(csv.DictReader(open(CSV, encoding='utf-8-sig')))
print('csv rows:', len(rows))
print('status:', Counter(r['status'] for r in rows))
print('unique titles:', len({r['title'] for r in rows}))
print('duplicate pages:', sum(1 for r in rows if int(r['title_dup_count']) > 1))
print('meta missing:', sum(1 for r in rows if r['meta_status'] == 'MISSING'))
print('meta short:', sum(1 for r in rows if r['meta_status'] == 'SHORT'))
print('meta ok:', sum(1 for r in rows if r['meta_status'] == 'OK'))
print('html_slug statuses:', Counter(r['html_slug'] for r in rows))
print('clean statuses:', Counter(r['http_clean'] for r in rows))
print('breadcrumb yes:', sum(1 for r in rows if r['breadcrumb'] == 'yes'))
print('bad url:', sum(1 for r in rows if 'BAD URL' in r['schema_flags']))
print('empty faq:', sum(1 for r in rows if 'EMPTY FAQ' in r['schema_flags']))
print('no image:', sum(1 for r in rows if 'NO IMAGE' in r['schema_flags']))
print('no date:', sum(1 for r in rows if 'NO DATE' in r['schema_flags']))

md = open(MD, encoding='utf-8').read()
print('md lines:', md.count('\n') + 1)
print('md 22-page table rows:', sum(1 for line in md.splitlines() if line.startswith('| `') and '**' in line and 'Status' not in line))
print('md has 53 group header:', '53 groups / 670 pages' in md)
print('md has 685 orphans:', '685 / 692' in md)

# copy deliverables into _audit/
os.makedirs(r'_audit', exist_ok=True)
shutil.copy2(CSV, r'_audit/search-index-audit-5cd66aa1.csv')
shutil.copy2(MD, r'_audit/SEO_AUDIT_2026-12-06_5cd66aa1_live.md')
print('copied to _audit/')