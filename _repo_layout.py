import os, re, subprocess, json

root = os.getcwd()
print('CWD:', root)
for f in ['_redirects','wrangler.toml','search-index.json','sitemap.xml','robots.txt','index.html','_about.html']:
    if os.path.exists(f):
        print(f, os.path.getsize(f))
print('--- _redirects:')
try:
    print(open('_redirects').read()[:2000])
except Exception as e:
    print('ERR', e)
print('--- wrangler.toml:')
print(open('wrangler.toml').read()[:1000])
print('--- index title/emojis:')
h = open('index.html', encoding='utf-8', errors='replace').read()
m = re.search(r'<title>(.*?)</title>', h, re.S)
print('title:', repr(m.group(1) if m else None))
print('emoji in index:', set(ch for ch in h if ord(ch) > 0x1F000))
print('len', len(h))
print('--- git log recent:')
print(subprocess.run(['git','log','--oneline','-8'], capture_output=True, text=True).stdout)
print('--- git status short:')
print(subprocess.run(['git','status','--short'], capture_output=True, text=True).stdout[:2000])