import subprocess
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
for url in ['https://example.com/', 'https://www.wikipedia.org/', 'https://5cd66aa1.knox-demand.pages.dev/page01-afford']:
    out = subprocess.run(['curl', '-s', '-D', '-', '-o', '/dev/null', '-A', UA, url], capture_output=True, text=True)
    print('=' * 20, url)
    for line in out.stdout.splitlines():
        if line.lower().startswith(('http/', 'x-robots', 'server', 'content-type')):
            print(line)
