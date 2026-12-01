import json, subprocess, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
idx = json.load(open('site_si.json'))
pages = idx['pages']

# Get all slugs
slugs = [p['slug'] for p in pages]
print(f"Total index entries: {len(slugs)}")

# Deduplicate slugs (keep order)
seen = set()
unique_slugs = []
for s in slugs:
    if s not in seen:
        seen.add(s)
        unique_slugs.append(s)
print(f"Unique slugs: {len(unique_slugs)}")

def fetch_status(url):
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", url], capture_output=True, text=True, timeout=30)
    return r.stdout.strip()

def fetch_body(url):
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

# Check for tracking params in slug
print(f"\nSlugs with tracking params (? or &): {[s for s in slugs if '?' in s or '&' in s]}")

# Also check for non-html or weird slugs
print(f"Slugs not ending in .html or /: {[s for s in slugs if not s.endswith('.html') and s != 'index.html' and not s.endswith('/')]}")
