import os, re, collections

files = [f for f in os.listdir('.') if f.endswith('.html')]
print('total html', len(files))
cats = collections.Counter()
for f in files:
    if f.startswith('_'):
        cats['_temp/underscore'] += 1
    elif f.startswith('page') and re.match(r'^page\d{3}[_-]', f):
        cats['pageNNN'] += 1
    elif f in ('index.html',):
        cats['index'] += 1
    else:
        cats['other'] += 1
print(cats)
print('--- other files:')
others = sorted(f for f in files if not f.startswith('_') and not (f.startswith('page') and re.match(r'^page\d{3}[_-]', f)))
print(len(others))
print(others[:100])
print('--- pageNNN count', len([f for f in files if re.match(r'^page\d{3}[_-]', f)]))