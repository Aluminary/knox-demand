import urllib.request, xml.etree.ElementTree as ET, json
for base in ['https://knox-demand.pages.dev', 'https://5cd66aa1.knox-demand.pages.dev']:
    try:
        req = urllib.request.Request(base + '/sitemap.xml', headers={'User-Agent': 'Mozilla/5.0'})
        data = urllib.request.urlopen(req, timeout=30).read()
        print('===', base, 'bytes:', len(data))
        print('content-type sample:', data[:60])
        try:
            root = ET.fromstring(data)
            locs = [u.findtext('{http://www.sitemaps.org/schemas/sitemap/0.9}loc') for u in root.findall('{http://www.sitemaps.org/schemas/sitemap/0.9}url')]
            print('sitemap urls:', len(locs))
            print('has about:', any('about.html' in (x or '') for x in locs))
            print('has glossary:', any('glossary.html' in (x or '') for x in locs))
            print('has page08:', any('page08-electrical' in (x or '') for x in locs))
            print('has page500:', any('page500' in (x or '') for x in locs))
            print('first:', locs[:2])
        except Exception as e:
            print('XML parse error:', e, data[:120])
    except Exception as e:
        print(base, 'error', e)
