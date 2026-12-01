import json, subprocess, re, os

d = json.load(open('/tmp/search-index.json'))
pages = d['pages']
print('TOTAL:', len(pages))
for p in pages:
    print(p['id'], '|', p['slug'], '|', p['title'][:45])
