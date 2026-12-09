import os, re
root = 'content'
hits = []
for f in sorted(os.listdir(root)):
    if not f.endswith('.html'):
        continue
    h = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
    for m in re.finditer(r'href="([^"]*page284[^"]*)"', h):
        hits.append((f, m.group(1)))
print('links to page284:', len(hits))
for x in hits:
    print(x)
print()
hits264 = []
for f in sorted(os.listdir(root)):
    if not f.endswith('.html'):
        continue
    h = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
    for m in re.finditer(r'href="([^"]*page264[^"]*)"', h):
        hits264.append((f, m.group(1)))
print('links to page264:', len(hits264))
for x in hits264:
    print(x)