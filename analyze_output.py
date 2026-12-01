import csv
import json

rows = []
with open('C:/Users/Nathans first comput/knox/audit_output.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

print("Total rows parsed:", len(rows))

# Find rows with empty slug
empty = [r for r in rows if not r.get('slug','').strip()]
print("Empty slug rows:", len(empty))
for r in empty[:5]:
    print("  empty:", repr(r))

# Check if any slug contains JSON-LD schema
for r in rows:
    s = r.get('slug','')
    if '@context' in s and '@type' in s:
        print("Schema found in slug field:", s[:150])
        break

# Check meta length distribution
meta_lens = []
for r in rows:
    m = (r.get('meta') or '').strip()
    if m:
        meta_lens.append(len(m))
if meta_lens:
    print("\nMeta description length: min=%d max=%d avg=%.1f" % (min(meta_lens), max(meta_lens), sum(meta_lens)/len(meta_lens)))
    # Show distribution
    short = [l for l in meta_lens if l < 100]
    print("Meta descriptions under 100 chars:", len(short))
    print("Meta descriptions under 60 chars:", len([l for l in meta_lens if l < 60]))

# Title length
title_lens = []
for r in rows:
    t = (r.get('title') or '').strip()
    if t:
        title_lens.append(len(t))
if title_lens:
    print("\nTitle length: min=%d max=%d avg=%.1f" % (min(title_lens), max(title_lens), sum(title_lens)/len(title_lens)))
