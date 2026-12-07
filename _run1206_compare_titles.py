import csv, re, os, collections

def local_title(path):
    f = os.path.join('content', path.lstrip('/').replace('/', '_') if not path.startswith('/') else path[1:] + '.html')
    # path like /page01-afford -> content/page01-afford.html
    if path == '/':
        f = 'content/index.html'
    else:
        f = 'content/' + path[1:] + '.html'
    try:
        h = open(f, encoding='utf-8', errors='ignore').read()
    except FileNotFoundError:
        return None
    m = re.search(r'<title[^>]*>(.*?)</title>', h, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

rows = list(csv.DictReader(open('_audit_live_20261206.csv', encoding='utf-8-sig')))
match = mismatch = missing = 0
examples = []
for r in rows:
    lt = local_title(r['path'])
    if lt is None:
        missing += 1
        continue
    if lt == r['title']:
        match += 1
    else:
        mismatch += 1
        if len(examples) < 40:
            examples.append((r['path'], r['title'], lt))
print("live vs local title: match", match, "mismatch", mismatch, "local missing", missing)
print("\nfirst 40 mismatches:")
for p, live, loc in examples:
    print(f"{p:<50} LIVE: {live[:70]}\n{'':<50} LOC : {loc[:70]}")
