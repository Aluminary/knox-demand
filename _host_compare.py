import subprocess, re
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
for host in ['5cd66aa1', 'e70725fe']:
    url = f'https://{host}.knox-demand.pages.dev/page01-afford'
    html = subprocess.run(['curl', '-s', '-A', UA, url], capture_output=True, text=True).stdout
    canon = bool(re.search(r'rel=["\']canonical', html, re.I))
    meta = bool(re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I))
    print(host, 'len', len(html), 'canonical', canon, 'meta desc', meta, 'malformed ld', 'https://https://' in html)
