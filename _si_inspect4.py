import json
d = json.load(open('si.json'))
print('top type', type(d).__name__, 'len', len(d))
pages = d.get('pages') if isinstance(d, dict) else d
print('pages', len(pages))
print('keys', list(pages[0].keys()) if pages else None)
print('first', json.dumps(pages[0], indent=1)[:800])
print('last', json.dumps(pages[-1], indent=1)[:500])
slugs = [str(p.get('slug','')) for p in pages]
print('unique slugs', len(set(slugs)))
print('sample slugs', slugs[:10], slugs[-10:])
print('total desc chars', sum(len(str(p.get('description',''))) for p in pages))