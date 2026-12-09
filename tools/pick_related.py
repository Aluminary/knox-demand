import os, json

root = 'content'
for img in ['img-home-repair.jpg', 'img-shoes.jpg']:
    p = os.path.join(root, img)
    print(img, os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else 0)

d = json.load(open(os.path.join(root, 'search-index.json'), encoding='utf-8'))
print('index pages', len(d['pages']))
for kw in ['footwear', 'shoe', 'home journey', 'story', 'mortgage', 'pre-approval', 'leaky faucet', 'hvac filter']:
    hits = [p for p in d['pages'] if kw in (p.get('title','') + ' ' + p.get('slug','')).lower()]
    print('\n##', kw, len(hits))
    for p in hits[:12]:
        print(' ', p['slug'], '|', p.get('title'))