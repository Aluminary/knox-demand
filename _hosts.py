import urllib.request, urllib.error, re, os, json

UA={'User-Agent':'Mozilla/5.0'}
for h in ['5cd66aa1','e70725fe','a2d8cfc8','3cae537a']:
    url=f'https://{h}.knox-demand.pages.dev/page01-afford.html'
    try:
        req=urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            body=r.read().decode('utf-8','ignore')
            st=r.status
    except urllib.error.HTTPError as e:
        st=e.code; body=e.read().decode('utf-8','ignore')
    except Exception as e:
        print(h, 'ERR', e); continue
    m=re.search(r'<title[^>]*>(.*?)</title>', body, re.S|re.I)
    print(h, st, len(body), '|', re.sub(r'\s+',' ',m.group(1)).strip()[:90] if m else 'NO TITLE')

print('\ncontent sitemap hosts:', sorted(set(re.findall(r'https://[a-z0-9]+\.knox-demand\.pages\.dev', open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()))))
print('content si pages:', len(json.load(open('content/search-index.json', encoding='utf-8'))['pages']) if os.path.exists('content/search-index.json') else 'NO')
