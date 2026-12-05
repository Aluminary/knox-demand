import json, os, subprocess, re

pages = json.load(open('search-index.json'))['pages']
in_idx = set(p['slug'] for p in pages)
local_pages = sorted(f for f in os.listdir('.') if re.match(r'^page\d{3}[_-]', f))
missing = [f for f in local_pages if f not in in_idx]
print('local pageNNN', len(local_pages), 'in si', len([f for f in local_pages if f in in_idx]), 'missing', len(missing))
print('sample missing', missing[:10])
print('--- git ls-files pageNNN count:')
out = subprocess.run(['git','ls-files'], capture_output=True, text=True).stdout.splitlines()
tracked = [f for f in out if re.match(r'^page\d{3}[_-]', f)]
print('tracked pageNNN', len(tracked), 'tracked missing si', len([f for f in tracked if f not in in_idx]))
print('tracked missing sample', [f for f in tracked if f not in in_idx][:10])
print('--- untracked pageNNN:')
st = subprocess.run(['git','status','--porcelain'], capture_output=True, text=True).stdout.splitlines()
untracked = [l[3:] for l in st if l.startswith('??') and re.match(r'^page\d{3}[_-]', l[3:])]
print('untracked pageNNN', len(untracked), untracked[:10])
print('--- status for index/page files:')
for f in ['index.html','search-index.json','sitemap.xml','robots.txt','page01-afford.html']:
    print(f, subprocess.run(['git','status','--porcelain','--',f], capture_output=True, text=True).stdout.strip() or 'clean')