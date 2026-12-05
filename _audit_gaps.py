import json, os, re, subprocess, collections

files = [f for f in os.listdir('.') if f.endswith('.html')]
in_idx = set(p['slug'] for p in json.load(open('search-index.json'))['pages'])
tempish = set(f for f in files if f.startswith('_') or f.startswith('live_') or f in ('live_home.html','live_p01.html','live_p03.html','live_p19.html','live_page01.html'))
real = [f for f in files if f not in tempish]
notidx = sorted(f for f in real if f not in in_idx)
print('real not in index', len(notidx))
p3 = [f for f in notidx if re.match(r'^page\d{3}[_-]', f)]
print('  pageNNN', len(p3))
other = [f for f in notidx if not re.match(r'^page\d{3}[_-]', f)]
print('  other', len(other))
print('  other list:', other)
print('\n2-digit page files local:', len([f for f in files if re.match(r'^page\d{2}[_-]', f)]))
print('2-digit in index:', len([f for f in files if re.match(r'^page\d{2}[_-]', f) and f in in_idx]))
print('2-digit not in index:', [f for f in files if re.match(r'^page\d{2}[_-]', f) and f not in in_idx][:30])

print('\n--- git:')
print(subprocess.run(['git','log','-5','--format=%h %cd %s','--date=short'], capture_output=True, text=True).stdout)
print('HEAD', subprocess.run(['git','rev-parse','--short','HEAD'], capture_output=True, text=True).stdout.strip())
print('5cd66aa1 is commit?', subprocess.run(['git','cat-file','-t','5cd66aa1'], capture_output=True, text=True).stdout.strip())
print('ancestor?', subprocess.run(['git','merge-base','--is-ancestor','5cd66aa1','HEAD'], capture_output=True, text=True).returncode)
print('\n--- tracked html counts:')
out = subprocess.run(['git','ls-files','*.html'], capture_output=True, text=True).stdout.splitlines()
print('tracked html', len(out))
print('tracked in index', len([f for f in out if f in in_idx]))
print('tracked not in index', len([f for f in out if f not in in_idx]))