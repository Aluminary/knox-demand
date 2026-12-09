import json, csv, os
os.chdir('content')
retired = set()
for r in csv.DictReader(open('../tools/near_duplicate_merges.csv', encoding='utf-8-sig')):
    retired.add(r['retired'])
d = json.load(open('search-index.json', encoding='utf-8'))
hits = [p['slug'] for p in d['pages'] if p['slug'] in retired]
print("index entries pointing at retired files:", len(hits))
for h in hits[:10]:
    print("  ", h)
# also check browse hrefs resolve
import re
t = open('browse.html', encoding='utf-8').read()
hrefs = set(re.findall(r'<a class="guide-card" href="([^"]+)"', t))
missing = [h for h in hrefs if not os.path.exists(h) and h not in retired]
print("browse cards:", len(hrefs), "missing targets:", len(missing))
for m in missing[:10]:
    print("  MISSING", m)
retired_in_browse = [h for h in hrefs if h in retired]
print("retired in browse:", len(retired_in_browse))