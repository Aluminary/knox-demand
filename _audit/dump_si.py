import json, sys

try:
    d = json.load(open(sys.argv[1]))
except Exception as e:
    print('PARSE ERROR', e)
    sys.exit(1)

print('root type:', type(d).__name__)
if isinstance(d, dict):
    print('keys:', list(d)[:10])
    pages = d.get('pages', [])
elif isinstance(d, list):
    pages = d
else:
    pages = []
print('pages:', len(pages))
print('first:', pages[0] if pages else None)