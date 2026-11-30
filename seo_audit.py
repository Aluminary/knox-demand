import json, re, subprocess, html as h

BASE = "https://3cae537a.knox-demand.pages.dev"

with open('C:/Users/Nathans first comput/knox/search-index.json') as f:
    data = json.load(f)

slugs = [p['slug'] for p in data.get('pages', [])]
slugs = [s for s in slugs if s != 'index.html']
pages = ['index.html'] + slugs
print("TOTAL_PAGES_TO_CHECK", len(pages))

def curl(url, timeout=25):
    r = subprocess.run(['curl', '-s', '--max-time', str(timeout), '-w', '\n%{http_code}', url], capture_output=True, text=True)
    out = r.stdout
    lines = out.strip().splitlines()
    code = lines[-1] if lines else '000'
    body = out.replace('\n' + code, '') if code != '000' else out
    return code, body

def extract_title(body):
    m = re.search(r'<title>(.*?)</title>', body, re.S)
    return h.unescape(m.group(1)).strip() if m else ''

def extract_h1(body):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    if not m:
        return ''
    return h.unescape(re.sub(r'<[^>]+>', ' ', m.group(1))).strip()

def extract_meta(body, name):
    escaped = name.replace('"', '&quot;')
    pat = r'<meta[^>]+name=["\']' + re.escape(name) + r'["\'][^>]+content=["\']([^"\']*)'
    m = re.search(pat, body, re.I)
    if not m:
        pat = r'<meta[^>]+property=["\']' + re.escape(name) + r'["\'][^>]+content=["\']([^"\']*)'
        m = re.search(pat, body, re.I)
    return m.group(1).strip() if m else ''

def has_jsonld(body):
    return bool(re.search(r'<script[^>]+application/ld\+json[^>]*>', body, re.I))

results = []
for slug in pages:
    # site serves extensionless URLs (308 redirects .html -> extensionless)
    url_slug = slug[:-5] if slug.endswith('.html') else slug
    url = BASE + '/' + url_slug
    code, body = curl(url)
    title = extract_title(body)
    h1 = extract_h1(body)
    meta = extract_meta(body, 'description')
    schema = has_jsonld(body)
    ok = (code == '200' and title)
    results.append((slug, code, title, h1, meta, schema, ok))

print()
print(f"{'Page':<32}{'HTTP':<7}{'Title':<45}{'H1':<40}{'Meta(desc)':<55}{'JSON-LD':<8}{'Status'}")
print('-' * 200)
for slug, code, title, h1, meta, schema, ok in results:
    print(f"{slug:<32}{code:<7}{h1[:38]:<38}{h1[:38]:<40}{meta[:45]:<45}{str(schema):<8}{'OK' if ok else 'CHECK'}")

print()
print("SUMMARY:", len(results), "pages checked,", sum(1 for r in results if r[6]), "OK")
