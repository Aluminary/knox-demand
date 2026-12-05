import json
rows = json.load(open('_live_audit_1204_fresh.json'))
for r in rows:
    if r['url'] in ('page01-afford.html', 'page04-hvac-filter.html'):
        print(r['url'])
        print(' title=', repr(r.get('title')))
        print(' h1=', repr(r.get('h1')), 'count=', r.get('h1_count'))
        print(' meta=', repr(r.get('meta_desc')))
        print(' ld=', r.get('ld_types'))
        print(' url_bugs=', bool(r.get('url_bugs')))
        print(' in_si=', r['in_si'])