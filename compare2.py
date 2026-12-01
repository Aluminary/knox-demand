import csv, json, os

# si slugs (with .html)
si = json.load(open('search-index.json', encoding='utf-8'))
si_slugs = set(p.get('slug','') for p in si.get('pages', []))
print('SI pages:', len(si_slugs))

# content/*.html files
content_html = set()
for f in os.listdir('content'):
    if f.endswith('.html'):
        content_html.add(f)
print('content/*.html files:', len(content_html))

# root-level html that are deployed pages (not template/source)
root_html = set()
for f in os.listdir('.'):
    if f.endswith('.html') and f not in ('audit_output.csv',):
        root_html.add(f)

# Normalize: si slug like 'page01-afford.html' -> rel to content dir
si_norm = set()
for s in si_slugs:
    # strip optional 'content/' prefix if present, keep .html
    si_norm.add(s)

missing = sorted(si_norm - content_html)
extra = sorted(content_html - si_norm)
print('SI slugs not matching a content HTML file:', len(missing))
for s in missing[:20]: print('   SI-only:', s)
print('content HTML files not in SI:', len(extra))
for s in extra[:20]: print('   content-only:', s)
