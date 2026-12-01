import csv, json, os, re

# All slugs from all_slugs.txt
all_slugs = set(open('all_slugs.txt', encoding='utf-8').read().splitlines())
print('all_slugs.txt lines:', len(all_slugs))

# Search-index JSON slugs (strip .html for URL, but keep as-is for compare)
si = json.load(open('search-index.json', encoding='utf-8'))
si_slugs = set(p.get('slug','') for p in si.get('pages', []))
print('search-index.json slugs:', len(si_slugs))

# Actual HTML files on disk
html_files = []
for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith('.html') and f != 'audit_output.csv':
            html_files.append(os.path.relpath(os.path.join(root, f), '.'))
print('html files on disk:', len(html_files))
disk_slugs = set(html_files)
print('html slugs:', sorted(disk_slugs)[:5])

# Compare
missing_from_si = sorted(disk_slugs - si_slugs)
missing_from_disk = sorted(si_slugs - disk_slugs)
print('HTML slugs NOT in search-index.json:', len(missing_from_si))
for s in missing_from_si[:40]:
    print('   MISSING from SI:', s)
print('search-index slugs NOT on disk:', len(missing_from_disk))
for s in missing_from_disk[:40]:
    print('   EXTRA on SI:', s)
