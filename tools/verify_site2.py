import os, re

root = 'content'
skip = set()
for line in open(os.path.join(root, '_redirects'), encoding='utf-8', errors='ignore'):
    line = line.strip()
    if line and not line.startswith('#'):
        skip.add(line.split()[0].lstrip('/'))

pages = [f for f in sorted(os.listdir(root)) if f.endswith('.html') and f not in skip]
bad = []
for f in pages:
    h = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
    for m in re.finditer(r'<(?:a|link)[^>]+href="([^"]+)"', h, re.I):
        l = m.group(1)
        if l.startswith(('/')) or l.startswith(('http://', 'https://', 'mailto:', 'tel:', 'data:', '#')):
            continue
        target = l.split('#')[0].split('?')[0]
        if not target:
            continue
        if not os.path.exists(os.path.join(root, target)):
            bad.append((f, l))
print('broken relative internal links', len(bad))
for x in bad[:20]:
    print(' ', x)