import json, sys, urllib.request, os
url = 'https://5cd66aa1.knox-demand.pages.dev/search-index.json'
try:
    with urllib.request.urlopen(url, timeout=30) as r:
        data = r.read()
    print('status', r.status, 'bytes', len(data))
    d = json.loads(data)
    print('type', type(d).__name__, 'len', len(d) if hasattr(d, '__len__') else '?')
    print(json.dumps(d[:1] if isinstance(d, list) else d, indent=1)[:1200])
except Exception as e:
    print('ERR', repr(e))
