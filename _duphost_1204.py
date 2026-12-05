import urllib.request, hashlib, re
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
for host in ['5cd66aa1', '49ac77ed']:
    for f in ['index.html', 'page19-bed-bug-bites.html']:
        u = f'https://{host}.knox-demand.pages.dev/{f}'
        try:
            req = urllib.request.Request(u, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                h = r.read().decode('utf-8', 'replace')
                t = re.search(r'<title>(.*?)</title>', h, re.S|re.I)
                print(host, f, r.status, len(h), hashlib.md5(h.encode()).hexdigest()[:12], (t.group(1).strip()[:80] if t else ''))
        except Exception as e:
            print(host, f, 'ERR', e)