import urllib.request, re
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124'
hosts = ['5cd66aa1', '6a017ec2', 'e70725fe', '49ac77ed']
for h in hosts:
    for path in ['/', '/page04-hvac-filter', '/robots.txt']:
        url = f'https://{h}.knox-demand.pages.dev{path}'
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=15) as r:
                body = r.read(3000).decode('utf-8', 'ignore')
                print(f'{h:10} {path:24} {r.status} x-robots={r.headers.get("X-Robots-Tag")!r} bytes={len(body)} html={"<!DOCTYPE html>" in body[:200]}')
        except Exception as e:
            print(f'{h:10} {path:24} ERR {e}')
    print()
