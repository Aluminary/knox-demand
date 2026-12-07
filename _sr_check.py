import subprocess
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
for p in ['/sitemap.xml', '/robots.txt', '/search-index.json']:
    url = 'https://5cd66aa1.knox-demand.pages.dev' + p
    out = subprocess.run(['curl', '-s', '-A', UA, '-w', '\n%{http_code} %{content_type} %{size_download}', url], capture_output=True, text=True)
    body, meta = out.stdout.rsplit('\n', 1)
    print('=' * 20, p, meta)
    print('first 160:', repr(body[:160]))
    print('is xml:', body.lstrip().lower().startswith('<?xml') or '<urlset' in body[:2000].lower())
    print('is text:', body.lstrip().lower().startswith('user-agent'))
