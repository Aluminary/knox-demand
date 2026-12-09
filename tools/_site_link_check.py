import os, re
root = 'content'
skip = set()
for line in open(os.path.join(root, '_redirects'), encoding='utf-8', errors='ignore'):
    line = line.strip()
    if line and not line.startswith('#'):
        skip.add(line.split()[0].lstrip('/'))
pages = [f for f in sorted(os.listdir(root)) if f.endswith('.html') and f not in skip]
bad_links = []
bad_imgs = []
for f in pages:
    h = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
    for m in re.finditer(r'<(?:a|link)[^>]+href="([^"]+)"', h, re.I):
        l = m.group(1)
        if "'" in l or '"' in l:
            continue
        if l.startswith(('http://', 'https://', 'mailto:', 'tel:', 'data:', '#')):
            continue
        target = l.split('#')[0].split('?')[0]
        if not target:
            continue
        if target.startswith('/'):
            cand = os.path.join(root, target.lstrip('/'))
            if not (os.path.exists(cand) or os.path.exists(cand + '.html') or target.lstrip('/') in skip or target.lstrip('/') + '.html' in skip):
                bad_links.append((f, l, 'root-absolute'))
        else:
            cand = os.path.join(root, target)
            if not (os.path.exists(cand) or os.path.exists(cand + '.html')):
                bad_links.append((f, l, 'relative'))
    for m in re.finditer(r'<img[^>]+src="([^"]+)"', h, re.I):
        src = m.group(1)
        if src.startswith(('http://', 'https://', 'data:')):
            continue
        src = src.split('#')[0].split('?')[0]
        cand = os.path.join(root, src)
        if not os.path.exists(cand):
            bad_imgs.append((f, src))
print('live pages:', len(pages))
print('broken internal links:', len(bad_links))
for x in bad_links[:40]:
    print(' ', x)
print('broken images:', len(bad_imgs))
for x in bad_imgs[:20]:
    print(' ', x)
print('remaining page284 references in html:')
for f in pages:
    h = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
    if 'page284_phone-phone-repair' in h:
        print(' ', f)