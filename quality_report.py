import csv
import json
import re

# Read the audit output
rows = []
with open('C:/Users/Nathans first comput/knox/audit_output.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

print("Total rows:", len(rows))

# Quality checks
issues = {
    'no_title': 0,
    'short_title': 0,
    'no_meta': 0,
    'no_h1': 0,
    'h1_contains_br': 0,
}

for r in rows:
    slug = r.get('slug', '').strip()
    if not slug:
        continue
    
    title = (r.get('title') or '').strip()
    h1 = (r.get('h1') or '').strip()
    meta = (r.get('meta') or '').strip()
    
    if not title:
        issues['no_title'] += 1
    elif len(title) < 30:
        issues['short_title'] += 1
    
    if not meta:
        issues['no_meta'] += 1
    
    if not h1:
        issues['no_h1'] += 1
    elif '<br' in h1.lower():
        issues['h1_contains_br'] += 1

print("\n=== QUALITY ISSUES ===")
for k, v in issues.items():
    print(f"  {k}: {v}")

# Print details for problematic pages
print("\n=== PAGES WITH SHORT TITLES (< 30 chars) ===")
for r in rows:
    title = (r.get('title') or '').strip()
    if len(title) < 30 and r.get('slug', '').strip():
        print(f"  {r['slug']}: '{title}'")

print("\n=== PAGES WITH NO META ===")
for r in rows:
    if (r.get('meta') or '').strip() == '' and r.get('slug', '').strip():
        print(f"  {r['slug']}")

print("\n=== PAGES WITH H1 CONTAINING <br/> ===")
for r in rows:
    h1 = (r.get('h1') or '').strip()
    if '<br' in h1.lower() and r.get('slug', '').strip():
        print(f"  {r['slug']}: '{h1}'")
