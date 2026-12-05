import json, os

p = 'search-index.json'
d = json.load(open(p, encoding='utf-8'))['pages']
print('pages:', len(d))
print('keys:', list(d[0].keys()))
print('first slug:', d[0].get('slug'))
print('last slug:', d[-1].get('slug'))
print('unique:', len(set(x.get('slug') for x in d)))
from collections import Counter
print('dupes:', [k for k, v in Counter(x.get('slug') for x in d).items() if v > 1][:10])

print('\n== _headers ==')
try:
    print(open('_headers', encoding='utf-8').read()[:2000])
except Exception as e:
    print('ERR', e)