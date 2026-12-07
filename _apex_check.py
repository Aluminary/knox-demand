import subprocess
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
for url in ['https://knox-demand.pages.dev/', 'https://knox-demand.pages.dev/page01-afford', 'https://e70725fe.knox-demand.pages.dev/page01-afford']:
    out = subprocess.run(['curl', '-s', '-L', '-A', UA, '-o', '/dev/null', '-D', '-', '-w', '\nFINAL %{http_code} %{url_effective} size=%{size_download}\n', url], capture_output=True, text=True)
    print('=' * 20, url)
    for line in out.stdout.splitlines():
        if line.lower().startswith(('http/', 'location:', 'x-robots', 'content-type')):
            print(line)
    print(out.stdout.strip().splitlines()[-1] if out.stdout.strip() else '')
