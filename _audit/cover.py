import json, os, re, sys

d = json.load(open('search-index.json'))
si = set(p['slug'] for p in d['pages'])

files = {}
for fn in sorted(os.listdir('content')):
    if not fn.endswith('.html'):
        continue
    files[fn] = os.path.getsize(os.path.join('content', fn))

print('content html files:', len(files))
print('search-index pages:', len(si))

missing_from_si = sorted(set(files) - si)
extra_in_si = sorted(si - set(files))
print('in content/ but NOT in search-index:', len(missing_from_si))
for s in missing_from_si[:40]:
    print('   ', s, files[s])
print('in search-index but NOT in content/:', len(extra_in_si))
for s in extra_in_si[:20]:
    print('   ', s)

# slugs with query/case issues
print('non-.html:', [s for s in si if not s.endswith('.html')][:5])
print('dup slugs:', len(si), len(set(si)))