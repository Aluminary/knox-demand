import subprocess, re, os

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
BASE = 'https://5cd66aa1.knox-demand.pages.dev'

def get(url):
    return subprocess.run(['curl', '-s', '-A', UA, url], capture_output=True, text=True).stdout

for live_path, local_path in [('/page01-afford', 'page01-afford.html'), ('/', 'index.html'), ('/page04-hvac-filter', 'page04-hvac-filter.html')]:
    live = get(BASE + live_path)
    local = open(local_path, encoding='utf-8', errors='replace').read() if os.path.exists(local_path) else ''
    print('=' * 30, live_path, 'live', len(live), 'local', len(local))
    for label, html in [('LIVE', live), ('LOCAL', local)]:
        canon = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', html, re.I)
        meta = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I)
        ld_bad = 'https://https://' in html
        print(label, 'canonical:', canon.group(0)[:160] if canon else None)
        print(label, 'meta desc:', (meta.group(0)[:160] if meta else None))
        print(label, 'malformed ld url:', ld_bad)
        print(label, 'x-robots meta:', bool(re.search(r'<meta[^>]+name=["\']robots', html, re.I)))
