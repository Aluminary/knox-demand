import csv, os, sys, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
p = os.path.join(ROOT, 'tools', 'near_duplicate_merges.csv')
rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
print("rows:", len(rows))
missing_canon = [r for r in rows if not os.path.exists(os.path.join('content', r['canonical']))]
print("missing canonical:", len(missing_canon))
for m in missing_canon[:10]:
    print("  ", m['retired'], "->", m['canonical'])
missing_retired = [r['retired'] for r in rows if os.path.exists(os.path.join('content', r['retired']))]
print("retired still present:", len(missing_retired), missing_retired[:5])
redir = open(os.path.join('content', '_redirects'), encoding='utf-8', errors='ignore').read()
missing_redir = [r['retired'] for r in rows if r['retired'] not in redir]
print("retired missing from _redirects:", len(missing_redir), missing_redir[:5])
# check for links to retired files across html
import re, glob
links = set()
for f in glob.glob('*.html'):
    t = open(f, encoding='utf-8', errors='ignore').read()
    for m in re.findall(r'(?:href|src)="([^"]+)"', t):
        links.add(m)
retired = set(r['retired'] for r in rows)
dangling = [l for l in links if l in retired or any(l.endswith(r) for r in retired)]
print("internal links pointing at retired files:", len(dangling))
for d in sorted(dangling)[:10]:
    print("  ", d)