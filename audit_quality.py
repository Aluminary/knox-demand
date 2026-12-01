import csv
import json
import re
import sys

# Read the audit output robustly
rows = []
with open('C:/Users/Nathans first comput/knox/audit_output.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

print("Total rows parsed:", len(rows))

# Check for blank slugs
blank = [r for r in rows if not r.get('slug') or r['slug'].strip() == '']
print("Rows with blank slug:", len(blank))

# Now analyze quality
issues = {
    'no_title': 0,
    'short_title': 0,
    'no_meta': 0,
    'short_meta': 0,
    'no_h1': 0,
    'h1_contains_br': 0,
    'no_schema': 0,
    'schema_invalid': 0,
    'schema_no_type': 0,
}

for r in rows:
    slug = r.get('slug', '').strip()
    if not slug:
        continue
    
    title = (r.get('title') or '').strip()
    h1 = (r.get('h1') or '').strip()
    meta = (r.get('meta') or '').strip()
    schema = (r.get('schema') or '').strip()
    
    # Title checks
    if not title:
        issues['no_title'] += 1
    elif len(title) < 30:
        issues['short_title'] += 1
    
    # Meta checks
    if not meta:
        issues['no_meta'] += 1
    elif len(meta) < 50:
        issues['short_meta'] += 1
    
    # H1 checks
    if not h1:
        issues['no_h1'] += 1
    elif '<br' in h1.lower() or '\n' in h1:
        issues['h1_contains_br'] += 1
    
    # Schema checks
    if not schema:
        issues['no_schema'] += 1
    else:
        # Try to parse as JSON
        try:
            # Handle the escaped JSON
            schema_clean = schema.replace('\\"', '"')
            ld = json.loads(schema_clean)
            if '@type' not in ld:
                issues['schema_no_type'] += 1
        except Exception:
            issues['schema_invalid'] += 1

print("\n=== QUALITY ISSUES ===")
for k, v in issues.items():
    print(f"  {k}: {v}")

# Print details for problematic pages
print("\n=== PAGES WITH NO META ===")
for r in rows:
    if (r.get('meta') or '').strip() == '' and r.get('slug', '').strip():
        print(f"  {r['slug']}")

print("\n=== PAGES WITH NO H1 ===")
for r in rows:
    if (r.get('h1') or '').strip() == '' and r.get('slug', '').strip():
        print(f"  {r['slug']}")
