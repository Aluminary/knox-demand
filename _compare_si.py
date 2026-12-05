import json, os, re

si = json.load(open('search-index.json', encoding='utf-8'))['pages']
si_slugs = {p['slug'] for p in si}

# content html files (exclude scratch/stale)
content = {f for f in os.listdir('content') if f.endswith('.html')}
root = {f for f in os.listdir('.') if f.endswith('.html')}

print('search-index:', len(si_slugs))
print('content html:', len(content))
print('root html:', len(root))

print('\nin SI but not in content:', sorted(si_slugs - content)[:40], 'count', len(si_slugs - content))
print('\nin content but not SI:', sorted(content - si_slugs)[:60], 'count', len(content - si_slugs))

# compare description / title consistency between SI and page01 local file
p01 = next(p for p in si if p['slug'] == 'page01-afford.html')
print('\nSI p01:', json.dumps({k: p01[k] for k in ['title','description']}, ensure_ascii=False)[:500])

print('\n== grep noindex / x-robots ==')
for rootdir, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '.audit_scratch', 'tmp')]
    for f in files:
        if f.endswith(('.html', '.js', '.json', '.toml', '.txt', '.md')):
            fp = os.path.join(rootdir, f)
            try:
                s = open(fp, encoding='utf-8', errors='ignore').read()
            except Exception:
                continue
            if 'x-robots' in s.lower() or ('noindex' in s.lower() and 'robots.txt' in f.lower()):
                print(fp, '->', [l.strip()[:160] for l in s.splitlines() if 'noindex' in l.lower() or 'x-robots' in l.lower()][:3])