import json, os, re
root = 'content'
sitemap = open(os.path.join(root, 'sitemap.xml'), encoding='utf-8').read()
browse = open(os.path.join(root, 'browse.html'), encoding='utf-8').read()
idx = json.load(open(os.path.join(root, 'search-index.json'), encoding='utf-8'))
print('sitemap has page284:', 'page284_phone-phone-repair' in sitemap)
print('browse has page284:', 'page284_phone-phone-repair' in browse)
print('index has page284:', any(p.get('slug') == 'page284_phone-phone-repair.html' for p in idx['pages']))
print('browse guides:', re.search(r'(\d+) live guides', browse).group(1))
print('index size:', len(idx['pages']))
redirs = open(os.path.join(root, '_redirects'), encoding='utf-8').read()
print('redirect line present:', '/page284_phone-phone-repair.html /page264_mobile-mobile-repair.html 301' in redirs)
print('page264 in sitemap:', 'page264_mobile-mobile-repair.html' in sitemap)
print('page264 in browse:', 'page264_mobile-mobile-repair.html' in browse)