import json, collections, os
p = '_live_audit_1204_fresh.json'
if os.path.exists(p):
    rows = json.load(open(p, encoding='utf-8'))
    print('rows', len(rows))
    print('status', collections.Counter(r.get('status') for r in rows))
    print('no title', sum(1 for r in rows if not r.get('title')))
    print('meta missing', sum(1 for r in rows if not r.get('meta_desc')))
    print('h1!=1', sum(1 for r in rows if r.get('h1_count') != 1))
    print('ld invalid', sum(1 for r in rows if r.get('ld_invalid')))
    print('url bugs', sum(1 for r in rows if r.get('url_bugs')))
    print('not in si', sum(1 for r in rows if not r.get('in_si')))
    print('sample keys', list(rows[0]) if rows else None)
    print('first row', json.dumps(rows[0], ensure_ascii=False)[:600] if rows else None)
else:
    print('missing', p)