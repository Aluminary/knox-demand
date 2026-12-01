import json, subprocess, re, concurrent.futures, html as html_mod

BASE = "https://5cd66aa1.knox-demand.pages.dev"
idx = json.load(open('site_si.json'))
pages = idx['pages']

slugs = []
seen = set()
for p in pages:
    s = p['slug']
    if s not in seen:
        seen.add(s)
        slugs.append(s)

def check_page(slug):
    url = BASE + "/" + slug
    # Get final status after redirects
    r = subprocess.run(["curl", "-s", "-L", "--max-redirs", "3", "-o", "/dev/null", "-w", "%{http_code}", url], capture_output=True, text=True, timeout=60)
    code = r.stdout.strip()
    # Get body
    body = subprocess.run(["curl", "-s", "-L", url], capture_output=True, text=True, timeout=60).stdout
    title = ""
    m = re.search(r'<title>(.*?)</title>', body, re.S | re.I)
    if m: title = html_mod.unescape(m.group(1)).strip()
    h1 = ""
    m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S | re.I)
    if m: h1 = html_mod.unescape(m.group(1)).strip()
    # Meta description - simpler regex
    meta = ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)["\']', body, re.I)
    if m: meta = html_mod.unescape(m.group(1)).strip()
    ld = len(re.findall(r'<script\s+type=["\']application/ld\+json["\']', body, re.I))
    status = 'OK' if code == '200' else code
    return (slug, code, title[:60], h1[:40], meta[:50], ld, status)

results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
    futures = {executor.submit(check_page, s): s for s in slugs}
    for i, fut in enumerate(concurrent.futures.as_completed(futures)):
        results.append(fut.result())
        if (i+1) % 200 == 0:
            print(f"Progress: {i+1}/{len(slugs)}")

results.sort(key=lambda x: x[0])

print(f"\n{'Page':<36} {'HTTP':<6} {'Title':<50} {'H1':<30} {'Meta':<45} {'Schema':<6} {'Status'}")
print('-'*190)
for slug, code, title, h1, meta, schema, status in results:
    print(f"{slug:<36} {code:<6} {title:<50} {h1:<30} {meta:<45} {str(schema):<6} {status}")

print("\n# SUMMARY")
print(f"Total pages: {len(results)}")
ok = [r for r in results if r[6]=='OK']
print(f"HTTP 200 (after redirect): {len(ok)}/{len(results)}")
non200 = [r for r in results if r[6] not in ('OK','200')]
if non200:
    print("Non-200 pages:")
    for f in non200:
        print(f"  {f[0]}: {f[1]}")
print(f"With JSON-LD: {sum(1 for r in results if r[5]>0)}/{len(results)}")
print(f"Missing title: {sum(1 for r in results if not r[2])}")
print(f"Missing H1: {sum(1 for r in results if not r[3])}")
print(f"Missing meta: {sum(1 for r in results if not r[4])}")
print(f"Missing JSON-LD: {sum(1 for r in results if r[5]==0)}")

missing_meta = [r[0] for r in results if not r[4]]
print(f"Pages missing meta description: {missing_meta}")

# Verify search index
index_slugs = set()
for p in pages:
    index_slugs.add(p['slug'])
site_slugs = set(r[0] for r in results)
missing_from_index = site_slugs - index_slugs
extra_in_index = index_slugs - site_slugs
print(f"\n# SLUG VERIFICATION")
print(f"Index slugs: {len(index_slugs)}")
print(f"Site pages found: {len(site_slugs)}")
print(f"Pages in site not in index: {missing_from_index if missing_from_index else 'NONE'}")
print(f"Slugs in index not found on site: {extra_in_index if extra_in_index else 'NONE'}")
