import re, sys

for f in sys.argv[1:]:
    s = open('content/' + f, encoding='utf-8', errors='ignore').read()
    m = re.search(r'<title>(.*?)</title>', s, re.S | re.I)
    print(f, '=>', m.group(1).strip() if m else 'NO TITLE')