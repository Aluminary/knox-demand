import json, os, re, glob, collections

si = json.load(open('search-index.json'))
print("SI keys:", list(si.keys())[:12])
pages = si.get('pages')
print("pages type:", type(pages), "len:", len(pages) if pages is not None else None)
if pages:
    print("first:", json.dumps(pages[0])[:500])

root_html = [f for f in glob.glob('*.html')]
content_html = glob.glob('content/*.html')
print("root html:", len(root_html), "content html:", len(content_html))

# slugs from content folder files (basename, strip .html)
cs = set(os.path.basename(f)[:-5] for f in content_html if os.path.isfile(f))
rs = set(os.path.basename(f)[:-5] for f in root_html)
print("content slugs:", len(cs), "root html:", len(rs))

# what does search index contain as slugs?
if pages:
    if isinstance(pages[0], dict):
        key = 'slug' if 'slug' in pages[0] else list(pages[0].keys())[0]
        slugs = [str(p.get('slug','')) for p in pages]
        print("slug key sample:", slugs[:10])
        print("unique slugs:", len(set(slugs)), "with .html:", sum(1 for s in slugs if s.endswith('.html')))
    else:
        print("pages is list of scalars:", pages[:5])

# missing: content slugs not in index
if pages and isinstance(pages[0], dict):
    idx = set(str(p.get('slug','')).replace('.html','') for p in pages)
    print("content slugs missing from SI:", len(cs - idx))
    print(sorted(list(cs - idx))[:15])
    print("SI slugs with no local content file:", len(idx - cs))
    print(sorted(list(idx - cs))[:15])