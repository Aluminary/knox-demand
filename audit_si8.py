import json, subprocess, re, concurrent.futures

BASE = "https://5cd66aa1.knox-demand.pages.dev"
idx = json.load(open('site_si.json'))
pages = idx['pages']

# Get all slugs (deduplicated)
slugs = []
seen = set()
for p in pages:
    s = p['slug']
    if s not in seen:
        seen.add(s)
        slugs.append(s)

def check_page(slug):
    url = BASE + "/" + slug
    # HTTP status
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", url], capture_output=True, text=True, timeout=30)
    code = r.stdout.strip()
    # Body
    body = subprocess.run(["curl", "-s", url], capture_output=True, text=True, timeout=30).stdout
    # Title
    m = re.search(r'<title>(.*?)</title>', body, re.S | re.I)
    title = m.group(1).strip() if m else ""
    # H1
    m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S | re.I)
    h1 = m.group(1).strip() if m else ""
    # meta description
    m = re.search(r'<meta\s+name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', body, re.I)
    meta = m.group(1) if m else ""
    # JSON-LD
    ld_count = len(re.findall(r'<script\s+type=["\']application/ld\+json["\']', body, re.I))
    # status label
    if code == '200':
        status = 'OK'
    elif code == '000':
        status = 'FAIL'
    else:
        status = 'HTTP_%s' % code
    return (slug, code, title[:60], h1[:40], meta[:50], ld_count, status)

# Process in parallel batches
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=15) as executor:
    futures = {executor.submit(check_page, s): s for s in slugs}
    for i, fut in enumerate(concurrent.futures.as_completed(futures)):
        slug = futures[fut]
        try:
            results.append(fut.result())
        except Exception as e:
            results.append((slug, 'ERR', str(e)[:40], '', '', 0, 'ERR'))
        if (i+1) % 100 == 0:
            print(f"Progress: {i+1}/{len(slugs)}")

# Sort for readability
results.sort(key=lambda x: x[0])

print(f"\n{'Page':<32} {'HTTP':<6} {'Title':<50} {'H1':<30} {'Meta':<45} {'Schema':<6} {'Status'}")
print('-'*190)
for slug, code, title, h1, meta, schema, status in results:
    print(f"{slug:<32} {code:<6} {title:<50} {h1:<30} {meta:<45} {str(schema):<6} {status}")

# Summary counts
print("\n# SUMMARY")
print(f"Total pages: {len(results)}")
print(f"HTTP 200: {sum(1 for r in results if r[1]=='200')}")
print(f"HTTP failures (non-200/ERR): {sum(1 for r in results if r[1] not in ('200','OK','ERR')) or sum(1 for r in results if r[6]=='ERR')}")
print(f"With JSON-LD: {sum(1 for r in results if r[5]>0)}/{len(results)}")
print(f"Missing title: {sum(1 for r in results if not r[2])}")
print(f"Missing H1: {sum(1 for r in results if not r[3])}")
print(f"Missing meta description: {sum(1 for r in results if not r[4])}")
