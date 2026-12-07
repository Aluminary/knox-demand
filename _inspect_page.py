import re, sys
for path in sys.argv[1:]:
    h = open(path, encoding='utf-8', errors='ignore').read()
    print('='*20, path, len(h))
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S|re.I)
    print('TITLE:', (t.group(1).strip() if t else 'NONE'))
    metas = re.findall(r'<meta[^>]*>', h, re.I)
    desc = [m for m in metas if re.search(r'name\s*=\s*["\']?description', m, re.I)]
    print('META DESC:', (re.sub(r'\s+',' ',desc[0])[:220] if desc else 'NONE'))
    h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S|re.I)
    print('H1 COUNT:', len(h1), 'TEXT:', [re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x))[:100] for x in h1])
    ld = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S|re.I)
    print('LD BLOCKS:', len(ld))
    if ld:
        s = ld[0]
        print('LD SNIP:', s[:300].replace('\n',' '))
        print('HAS https://https://:', 'https://https://' in s)
