import os, re, subprocess, json, urllib.request, ssl
print('local search.html exists:', os.path.exists('search.html'), os.path.getsize('search.html') if os.path.exists('search.html') else 0)
if os.path.exists('search.html'):
    t = open('search.html', encoding='utf-8', errors='replace').read()
    m = re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
    print('local title:', re.sub(r'\s+', ' ', m.group(1)).strip() if m else None)
    print('local h1:', re.findall(r'<h1[^>]*>(.*?)</h1>', t, re.S | re.I)[:2])
print(subprocess.run(['git','ls-files','--','search.html','about.html','glossary.html','home.html'], capture_output=True, text=True).stdout)

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()
req = urllib.request.Request('https://5cd66aa1.knox-demand.pages.dev/search.html', headers={'User-Agent': UA})
with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
    body = r.read().decode('utf-8', 'replace')
blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', body, re.S | re.I)
print('\nlive search.html schema blocks:', len(blocks))
for b in blocks:
    print(b[:1000])
print('\nh1 count:', len(re.findall(r'<h1', body, re.I)))
print('h2 count:', len(re.findall(r'<h2', body, re.I)))