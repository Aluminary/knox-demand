import os, re, json
from collections import Counter

# Analyze local content pages for metadata + JSON-LD
rows = []
for f in sorted(os.listdir('content')):
    if not f.endswith('.html'):
        continue
    p = os.path.join('content', f)
    body = open(p, encoding='utf-8', errors='replace').read()
    m = re.search(r'<title>(.*?)</title>', body, re.S)
    title = re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)', body, re.I)
    meta = m.group(1).strip() if m else ''
    m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    h1 = re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else ''
    ld_blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', body, re.S)
    types = []
    for b in ld_blocks:
        try:
            obj = json.loads(b.strip())
            types.append(obj.get('@type'))
        except Exception:
            types.append('INVALID')
    rows.append((f, title, h1, meta, len(ld_blocks), ld_blocks, types))

print('total content html:', len(rows))
print('empty title:', sum(1 for r in rows if not r[1]))
print('empty h1:', sum(1 for r in rows if not r[2]))
print('empty meta:', sum(1 for r in rows if not r[3]))
print('jsonld block count dist:', Counter(r[4] for r in rows).most_common())
print('jsonld types:', Counter([t for r in rows for t in r[6]]).most_common())
print()
print('Sample rows (first 8):')
for r in rows[:8]:
    print('  ', r[0], '| title:', r[1][:40], '| h1:', r[2][:30], '| meta:', r[3][:30], '| blocks:', r[4], '| types:', r[6])
