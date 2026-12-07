import subprocess, re, hashlib

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
hosts = ['5cd66aa1', 'e70725fe', 'a2d8cfc8']
for h in hosts:
    for path in ['/page01-afford', '/']:
        url = f'https://{h}.knox-demand.pages.dev{path}'
        out = subprocess.run(['curl', '-s', '-D', '-', '-A', UA, url], capture_output=True, text=True)
        hdr, _, body = out.stdout.partition('\r\n\r\n')
        if not body:
            hdr, _, body = out.stdout.partition('\n\n')
        head = body[:20000]
        meta_robots = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*>', head, re.I)
        meta_desc = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', head, re.I)
        print('=' * 30, h, path)
        for line in hdr.splitlines():
            if line.lower().startswith(('http/', 'x-robots', 'content-type', 'content-length')):
                print(' ', line.strip())
        print('  meta robots:', meta_robots.group(0)[:200] if meta_robots else None)
        print('  meta desc:', bool(meta_desc))
        print('  title:', re.search(r'<title>(.*?)</title>', body, re.S|re.I).group(1).strip()[:80] if re.search(r'<title>(.*?)</title>', body, re.S|re.I) else None)
        print('  bytes:', len(body), 'md5:', hashlib.md5(body.encode()).hexdigest()[:8])
