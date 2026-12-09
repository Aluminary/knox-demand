import os, re, glob

root = 'content'
skip = set()
for line in open(os.path.join(root, '_redirects'), encoding='utf-8', errors='ignore'):
    line = line.strip()
    if line and not line.startswith('#'):
        skip.add(line.split()[0].lstrip('/'))

pages = [f for f in sorted(os.listdir(root)) if f.endswith('.html') and f not in skip]
print('live pages', len(pages))

bad_links = []
bad_imgs = []
blobs = []
for f in pages:
    h = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
    for m in re.finditer(r'<(?:a|link)[^>]+href="([^"]+)"', h, re.I):
        l = m.group(1)
        if l.startswith(('http://', 'https://', 'mailto:', 'tel:', 'data:', '#')):
            continue
        target = l.split('#')[0].split('?')[0]
        if not target:
            continue
        if not os.path.exists(os.path.join(root, target)):
            bad_links.append((f, l))
    for m in re.finditer(r'<img[^>]+src="([^"]+)"', h, re.I):
        src = m.group(1)
        if src.startswith(('http://', 'https://', 'data:')):
            continue
        if not os.path.exists(os.path.join(root, src.split('#')[0].split('?')[0])):
            bad_imgs.append((f, src))
    low = h.lower()
    for token in ['lorem ipsum', 'placeholder text', 'todo', 'fixme', '{{', '}}']:
        if token in low:
            blobs.append((f, token))

print('broken internal links', len(bad_links))
for x in bad_links[:20]:
    print(' ', x)
print('broken images', len(bad_imgs))
for x in bad_imgs[:20]:
    print(' ', x)
print('blob tokens', len(blobs))
for x in blobs[:20]:
    print(' ', x)