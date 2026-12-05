import sys, os
sys.path.insert(0, '.')
from local_audit import parse

for f in ['page93_exterior-exterior-repair.html', 'page100_exterior-exterior-repair-cost.html', 'page01-afford.html', 'page04-hvac-filter.html', 'index.html']:
    d = parse(f)
    print(f, 'H1S=', d['h1s'], 'TITLE=', d['title'][:60], 'LD=', d['ld_blocks'], d['types'][:3])

print('\nfiles with 0 h1 (first 30):')
n = 0
for f in sorted(os.listdir('.')):
    if f.endswith('.html') and os.path.isfile(f):
        d = parse(f)
        if not d['h1s']:
            n += 1
            if n <= 30:
                print(' ', f, '| title:', d['title'][:60], '| ld:', d['ld_blocks'])
print('total 0 h1:', n)
