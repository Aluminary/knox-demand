import re, sys, os

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content')
for f in sys.argv[1:]:
    p = os.path.join(root, f)
    s = open(p, encoding='utf-8', errors='ignore').read()
    body = re.sub(r'<script.*?</script>', '', s, flags=re.S | re.I)
    body = re.sub(r'<style.*?</style>', '', body, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', body)
    words = len(re.findall(r"[A-Za-z0-9][A-Za-z'’\-]*", text))
    print(words, f)