import requests, json
si = requests.get('https://knox-demand.pages.dev/search-index.json', timeout=30).json()
pages = si.get('pages', si) if isinstance(si, dict) else si
d = {p['slug']: p for p in pages}
for s in ['page70_clothing-clothing-repairs.html', 'page70-clothing-clothing-repairs.html',
          'page01-afford.html', 'page05-unclog-sink.html', 'page08-electrical.html']:
    print(s, '->', d.get(s, {}).get('title', 'MISSING'))
print('total', len(pages))
