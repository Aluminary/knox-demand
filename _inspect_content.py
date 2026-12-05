import os, time

root = 'content'
files = [f for f in os.listdir(root) if f.endswith('.html')]
print('content html files:', len(files))
nonpage = [f for f in files if not (f.startswith('page') and f.endswith('.html'))]
print('non-page-ish:', nonpage[:20])
for fn in ['sitemap.xml', 'robots.txt', 'search-index.json', 'index.html']:
    p = os.path.join(root, fn)
    print(fn, 'exists' if os.path.exists(p) else 'MISSING')

mtimes = [(os.path.getmtime(os.path.join(root, f)), f) for f in os.listdir(root)]
mtimes.sort(reverse=True)
print('newest 10 in content:')
for m, f in mtimes[:10]:
    print(' ', time.strftime('%Y-%m-%d %H:%M', time.localtime(m)), f)