import json
d = json.load(open('/c/Users/Nathans first comput/knox/site_si.json'))
pages = d['pages']
# Check homepage JSON-LD
homepage = [p for p in pages if p['slug'] == 'index.html'][0]
print(json.dumps(homepage, indent=2))
