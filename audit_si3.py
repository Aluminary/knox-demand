import json, subprocess, sys, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
INDEX = "search-index.json"

# Load index
idx = json.load(open(INDEX))
pages = idx['pages']
print(f"# Index pages: {len(pages)}")
expected = {p['slug'] for p in pages}
print(f"# Expected slugs: {len(expected)}")

def fetch(url):
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", url], capture_output=True, text=True, timeout=30)
    return r.stdout.strip()

def get_body(url):
    r = subprocess.run(["curl", "-s", url], capture_output=True, text=True, timeout=30)
    return r.stdout

def extract(html, tag, attr=None):
    m = re.search(r'<%s\b[^>]*>(.*?)</%s>' % (tag, tag), html, re.S | re.I)
    if not m:
        return None
    inner = m.group(1)
    if attr == 'content':
        mm = re.search(r'content=["\']([^"\']*)["\']', inner)
        return mm.group(1) if mm else None
    return inner.strip()

def extract_jsonld(html):
    results = []
    for m in re.finditer(r'<script\s+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S):
        try:
            data = json.loads(m.group(1))
            results.append(json.dumps(data)[:300])
        except Exception:
            pass
    return results

rows = []
for p in pages:
    slug = p['slug']
    url = BASE + "/" + slug
    code = fetch(url)
    html = get_body(url)
    title = extract(html, 'title')
    h1 = extract(html, 'h1')
    meta = extract(html, 'meta', 'content')
    # meta description specifically
    md = None
    m = re.search(r'<meta\s+name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', html, re.I)
    if m: md = m.group(1)
    ld = extract_jsonld(html)
    schema_ok = len(ld) > 0
    # status
    if code == '200':
        status = 'OK'
    elif code == '000':
        status = 'FAIL'
    else:
        status = 'HTTP_%s' % code
    rows.append((slug, code, title, h1, md, schema_ok, status))

# Print table
print(f"\n{'Page':<32} {'HTTP':<6} {'Title':<55} {'H1':<30} {'Meta':<45} {'Schema':<6} {'Status'}")
print('-'*200)
for slug, code, title, h1, meta, schema_ok, status in rows:
    print(f"{slug:<32} {code:<6} {title[:53]:<55} {h1[:28]:<30} {str(meta)[:43]:<45} {str(schema_ok):<6} {status}")

# Verify: all content slugs referenced in index
print("\n# Verification checks")
# 1. all slugs in index present on site
missing = []
for p in pages:
    slug = p['slug']
    code = fetch(BASE + "/" + slug)
    if code != '200':
        missing.append(slug)
print(f"1. Pages in index returning HTTP 200: {len(pages)-len(missing)}/{len(pages)}")
if missing:
    print("   MISSING (not 200):", missing)

# 2. index slugs vs actual content files
content_files = set()
for f in __import__('os').listdir('content'):
    if f.endswith('.html'):
        content_files.add(f)
print(f"2. Content files on disk: {len(content_files)}")

# 3. cross-check: are there index entries without matching content files?
no_content = [p['slug'] for p in pages if p['slug'] not in content_files]
print(f"3. Index slugs with no matching content file: {no_content if no_content else 'NONE'}")

# 4. are there content files not in the index?
not_indexed = [f for f in content_files if f not in expected]
print(f"4. Content files missing from index: {not_indexed if not_indexed else 'NONE'}")

# 5. title/metadata summary
no_title = [r[0] for r in rows if not r[2]]
no_meta = [r[0] for r in rows if not r[4]]
no_h1 = [r[0] for r in rows if not r[3]]
no_schema = [r[0] for r in rows if not r[5]]
print(f"5. Missing <title>: {no_title if no_title else 'NONE'}")
print(f"6. Missing meta description: {no_meta if no_meta else 'NONE'}")
print(f"7. Missing <h1>: {no_h1 if no_h1 else 'NONE'}")
print(f"8. Missing JSON-LD: {no_schema if no_schema else 'NONE'}")
