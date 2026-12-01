import json
d = json.load(open('site_si.json'))
pages = d['pages']
print('total entries:', len(pages))
print('keys:', list(pages[0].keys()))
print('sample:', json.dumps(pages[0]))
