import json, os, glob

# Canonical page set: content/*.html on disk
disk = set()
for p in glob.glob('/c/Users/Nathans first comput/knox/content/**/*.html', recursive=True):
    rel = os.path.relpath(p, '/c/Users/Nathans first comput/knox')
    disk.add(rel)

# search-index.json slugs
with open('/c/Users/Nathans first comput/knox/search-index.json') as f:
    si = json.load(f)
si_slugs = set()
si_entries = 0
for pg in si.get('pages', []):
    si_entries += 1
    sl = pg.get('slug', '')
    si_slugs.add(sl)

print('disk pages (content/):', len(disk))
print('si entries:', si_entries, 'si unique slugs:', len(si_slugs))
print('disk set:', sorted(disk)[:5], '...', sorted(disk)[-5:])

missing = sorted(disk - si_slugs)
extra = sorted(si_slugs - disk)
print('MISSING from si (disk - si):', len(missing))
for m in missing: print('   -', m)
print('EXTRA in si (si - disk):', len(extra))
for e in extra: print('   +', e)
