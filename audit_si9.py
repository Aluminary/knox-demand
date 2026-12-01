import json, subprocess, re, concurrent.futures, html as html_mod

BASE = "https://5cd66aa1.knox-demand.pages.dev"
idx = json.load(open('site_si.json'))
pages = idx['pages']

# Deduplicate slugs
slugs = []
seen = set()
for p in pages:
    s = p['slug']
    if s not in seen:
        seen.add(s)
        slugs.append(s)

def check_page(slug):
    url = BASE + "/" + slug
    # Follow redirects, get final status and body
    r = subprocess.run(["curl", "-s", "-L", "--max-redirs", "5", "-o", "/dev/null", "-w", "%{http_code}", url], capture_output=True, text=True, timeout=60)
    code = r.stdout.strip()
    # Fetch body
    body = subprocess.run(["curl", "-s", "-L", url], capture_output=True, text=True, timeout=60).stdout
    title = ""
    m = re.search(r'<title>(.*?)</title>', body, re.S | re.I)
    if m: title = html_mod.unescape(m.group(1)).strip()
    h1 = ""
    m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S | re.I)
    if m: h1 = html_mod.unescape(m.group(1)).strip()
    meta = ""
    m = re.search(r'<meta\s+name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', body, re.I)
    if m: meta = html_mod.unescape(m.group(1)).strip()
    ld = len(re.findall(r'<script\s+type=["\']application/ld\+json["\']', body, re.I))
    if code == '200':
        status = 'OK'
    else:
        status = code
    return (slug, code, title[:60], h1[:40], meta[:50], ld, status)

results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=15) as executor:
    futures = {executor.submit(check_page, s): s for s in slugs}
    for i, fut in enumerate(concurrent.futures.as_completed(futures)):
        results.append(fut.result())
        if (i+1) % 100 == 0:
            print(f"Progress: {i+1}/{len(slugs)}")

results.sort(key=lambda x: x[0])

print(f"\n{'Page':<36} {'HTTP':<6} {'Title':<50} {'H1':<30} {'Meta':<45} {'Schema':<6} {'Status'}")
print('-'*190)
for slug, code, title, h1, meta, schema, status in results:
    print(f"{slug:<36} {code:<6} {title:<50} {h1:<30} {meta:<45} {str(schema):<6} {status}")

print("\n# SUMMARY")
print(f"Total pages: {len(results)}")
print(f"HTTP 200: {sum(1 for r in results if r[1]=='200')}")
print(f"AFTER REDIRECT 200: {sum(1 for r in results if r[6]=='OK')}")
failures = [r for r in results if r[6] not in ('OK','200')]
if failures:
    print(f"Non-200 pages ({len(failures)}):")
    for f in failures:
        print(f"  {f[0]}: {f[1]}")
print(f"With JSON-LD: {sum(1 for r in results if r[5]>0)}/{len(results)}")

missing_title = [r[0] for r in results if not r[2]]
missing_h1 = [r[0] for r in results if not r[3]]
missing_meta = [r[0] for r in results if not r[4]]
missing_schema = [r[0] for r in results if r[5]==0]
print(f"Missing title: {len(missing_title)} - {missing_title}")
print(f"Missing H1: {len(missing_h1)} - {missing_h1}")
print(f"Missing meta: {len(missing_meta)} - {missing_meta}")
print(f"Missing JSON-LD: {len(missing_schema)} - {missing_schema}")
