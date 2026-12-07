import subprocess, json
base = 'https://5cd66aa1.knox-demand.pages.dev'
paths = ['/', '/index.html', '/search-index.json', '/robots.txt', '/sitemap.xml', '/about.html', '/bed-bugs.html']
for p in paths:
    url = base + p
    out = subprocess.run(['curl', '-s', '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36', '-w', '\n%{http_code} %{size_download}\n', url], capture_output=True, text=True)
    parts = out.stdout.rsplit('\n', 2)
    print(p, '|', parts[-1], '| first120:', repr(parts[-2][:120]))
