import os, re

root = 'content'
redirect_line = '/page284_phone-phone-repair.html /page264_mobile-mobile-repair.html 301'
rp = os.path.join(root, '_redirects')
text = open(rp, encoding='utf-8').read()
if redirect_line not in text:
    if not text.endswith('\n'):
        text += '\n'
    text += redirect_line + '\n'
    open(rp, 'w', encoding='utf-8').write(text)
    print('redirect added')
else:
    print('redirect already present')

changed = []
for f in sorted(os.listdir(root)):
    if not f.endswith('.html'):
        continue
    p = os.path.join(root, f)
    h = open(p, encoding='utf-8').read()
    orig = h
    h = h.replace('page284_phone-phone-repair.html', 'page264_mobile-mobile-repair.html')
    h = h.replace('/page284_phone-phone-repair"', '/page264_mobile-mobile-repair.html"')
    h = h.replace('/page284_phone-phone-repair>', '/page264_mobile-mobile-repair.html>')
    if h != orig:
        open(p, 'w', encoding='utf-8').write(h)
        changed.append(f)
print('pages updated:', len(changed))
for f in changed:
    print(' ', f)