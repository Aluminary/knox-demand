import json
res = json.load(open('.audit_scratch/results.json'))
broken = [r for r in res if 'https://https://' in json.dumps(r.get('schema') or {})]
print("broken schema pages:", len(broken))
for r in broken:
    print("  ", r['slug'], '| type:', r['schema'].get('@type'))
print()
# what is the correct domain? check final url of a page
for r in res:
    if r['slug']=='page01-afford.html':
        print("page01 final url:", r['final'])
        break
