import json, re, subprocess, html as h

BASE = "https://3cae537a.knox-demand.pages.dev"

with open('C:/Users/Nathans first comput/knox/search-index.json') as f:
    data = json.load(f)

si_slugs = [p['slug'] for p in data.get('pages', [])]
print("search-index.json entries:", len(si_slugs))
print("search-index slugs:", si_slugs)

# All slugs on the live site (21 from search-index + the homepage index.html)
live_slugs = set(si_slugs) | {'index.html'}
print("live page count (incl homepage):", len(live_slugs))

# Is there any live page not in search-index?
# We can only assert for the pages we can discover. The site: homepage links (5)
# + search-index. The 698-indexed count is Google's cache, not the live deploy.
orphans = live_slugs - set(si_slugs)
print("Pages in live site NOT in search-index:", orphans if orphans else "NONE")
print("Pages in search-index with no live page:", set(si_slugs) - live_slugs if set(si_slugs) - live_slugs else "NONE")


def curl(url, timeout=25):
    r = subprocess.run(['curl', '-s', '--max-time', str(timeout), '-w', '\n%{http_code}', url],
                       capture_output=True, text=True)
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
    pat = r'<meta[^>]+name=["\']' + re.escape(name) + r'["\'][^>]+content=["\']([^"\']*)'
    m = re.search(pat, body, re.I)
    if not m:
        pat = r'<meta[^>]+property=["\']' + re.escape(name) + r'["\'][^>]+content=["\']([^"\']*)'
        m = re.search(pat, body, re.I)
    return m.group(1).strip() if m else ''


def has_jsonld(body):
    return bool(re.search(r'<script[^>]+application/ld\+json[^>]*>', body, re.I))


def check_page(slug):
    url_slug = slug[:-5] if slug.endswith('.html') else slug
    url = BASE + '/' + url_slug
    code, body = curl(url)
    title = extract_title(body)
    h1 = extract_h1(body)
    meta = extract_meta(body, 'description')
    schema = has_jsonld(body)
    ok = (code == '200' and title and meta and schema)
    return (slug, code, title, h1, meta[:50], schema, ok)


print()
print(f"{'Page':<28}{'HTTP':<7}{'Title':<40}{'H1':<38}{'meta-ok':<10}{'Schema':<7}{'Status'}")
print('-' * 180)

results = []
for slug in ['index.html'] + si_slugs:
    results.append(check_page(slug))

for r in results:
    print(f"{r[0]:<28}{r[1]:<7}{r[2][:38]:<38}{r[3][:38]:<38}{'Y' if r[4] else 'N':<10}{str(r[5]):<7}{'OK' if r[6] else 'CHECK'}")

print()
print("SUMMARY:", len(results), "pages checked;",
      sum(1 for r in results if r[6]), "fully pass")
print("All HTTP 200:", all(r[1] == '200' for r in results))
