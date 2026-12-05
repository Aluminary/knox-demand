import subprocess, json, os, re, sys

base = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'

def get(path, timeout=30):
    url = base + '/' + path.lstrip('/')
    try:
        out = subprocess.run(['curl', '-sS', '-L', '--max-time', str(timeout), '-A', UA, '-w', '\n%{http_code}', url],
                             capture_output=True, text=True, timeout=timeout + 15)
        txt = out.stdout
        if '\n' in txt:
            body, code = txt.rsplit('\n', 1)
        else:
            body, code = txt, out.stderr or '000'
        return code, body
    except Exception as e:
        return 'ERR', str(e)

for p in ['', 'sitemap.xml', 'search-index.json', 'robots.txt', 'index.html']:
    code, body = get(p)
    print('/' + p, code, len(body))
    if p == 'sitemap.xml':
        locs = re.findall(r'<loc>(.*?)</loc>', body)
        print('  sitemap locs:', len(locs))
        print('  first:', locs[:3])
        print('  last:', locs[-3:])