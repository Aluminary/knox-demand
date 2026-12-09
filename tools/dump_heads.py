import re, sys, os

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content')
for fn in sys.argv[1:]:
    p = os.path.join(root, fn)
    if not os.path.exists(p):
        print('MISSING', fn)
        continue
    s = open(p, encoding='utf-8').read()
    print('=' * 100)
    print(fn, 'bytes:', len(s))
    m = re.search(r'<title>(.*?)</title>', s, re.S)
    print('TITLE:', m.group(1) if m else None)
    for h in re.findall(r'<h2[^>]*>(.*?)</h2>', s, re.S):
        print('  H2:', re.sub('<[^>]+>', '', h).strip()[:110])
    # word count of body text
    body = re.sub(r'<script.*?</script>', '', s, flags=re.S | re.I)
    body = re.sub(r'<style.*?</style>', '', body, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', body)
    print('  WORDS:', len(re.findall(r"[A-Za-z0-9][A-Za-z'’\-]*", text)))