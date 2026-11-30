import json, re, subprocess, html as h, concurrent.futures

BASE = "https://3cae537a.knox-demand.pages.dev"

with open('C:/Users/Nathans first comput/knox/search-index.json') as f:
    si_pages = json.load(f)['pages']
si_slugs = set(p['slug'] for p in si_pages)
print("search-index entries:", len(si_slugs))

with open('C:/Users/Nathans first comput/knox/all_slugs.txt') as f:
    slugs = [l.strip() for l in f if l.strip()]
print("root html slugs:", len(slugs))

def curl(url, timeout=20):
    r = subprocess.run(['curl','-s','--max-time',str(timeout),'-w','\n%{http_code}',url],
                       capture_output=True, text=True)
    out = r.stdout
    lines = out.strip().splitlines()
    code = lines[-1] if lines else '000'
    body = out.replace('\n'+code, '') if code != '000' else out
    return code, body

def extract_title(body):
    m = re.search(r'<title>(.*?)</title>', body, re.S)
    return h.unescape(m.group(1)).strip() if m else ''

def extract_h1(body):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    if not m: return ''
    return h.unescape(re.sub(r'<[^>]+>',' ',m.group(1))).strip()

def extract_meta(body, name):
    pat = r'<meta[^>]+name=["\']'+re.escape(name)+r'["\'][^>]+content=["\']([^"\']*)'
    m = re.search(pat, body, re.I)
    if not m:
        pat = r'<meta[^>]+property=["\']'+re.escape(name)+r'["\'][^>]+content=["\']([^"\']*)'
        m = re.search(pat, body, re.I)
    return m.group(1).strip() if m else ''

def has_jsonld(body):
    return bool(re.search(r'<script[^>]+application/ld\+json[^>]*>', body, re.I))

def check(slug):
    url = BASE + '/' + slug
    code, body = curl(url)
    title = extract_title(body)
    h1 = extract_h1(body)
    meta = extract_meta(body, 'description')
    schema = has_jsonld(body)
    return (slug, code, title, h1, meta, schema)

results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    for r in ex.map(check, slugs):
        results.append(r)

ok200 = sum(1 for r in results if r[1]=='200')
not200 = [(r[0],r[1]) for r in results if r[1]!='200']
print()
print(f"Checked {len(results)} pages. HTTP200: {ok200}, non-200: {len(not200)}")
if not200:
    print("Non-200 list:", not200[:50])

# Table
print(f"{'Page':<42}{'HTTP':<7}{'Title':<44}{'H1':<42}{'Meta':<42}{'JSON-LD':<8}{'Status'}")
print('-'*220)
for slug, code, title, h1, meta, schema in results:
    print(f"{slug:<42}{code:<7}{title[:42]:<42}{h1[:40]:<40}{meta[:40]:<40}{str(schema):<8}{'OK' if (code=='200' and title) else 'CHECK'}")

# search-index coverage
live_slugs = set(r[0] for r in results)
missing = si_slugs - live_slugs
extra = live_slugs - si_slugs
print()
print("search-index slugs NOT live:", sorted(missing) if missing else "NONE")
print("live slugs not in search-index:", len(extra), sorted(extra)[:20])
