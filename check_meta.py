import json, re

# 1) title length distribution across index pages (from live served HTML)
with open('search-index.json', encoding='utf-8', errors='replace') as f:
    idx = json.load(f)
slugs = [p['slug'].replace('.html','') for p in idx['pages']]

def fetch(url, timeout=20):
    import urllib.request, urllib.error
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read() if e.fp else b""
    except Exception as e:
        return None, str(e).encode()

short, long = [], []
lens = []
for slug in slugs:
    status, html = fetch("https://5cd66aa1.knox-demand.pages.dev/"+slug)
    if status != 200:
        continue
    try:
        t = html.decode('utf-8','replace')
    except Exception:
        continue
    m = re.search(r'<title>(.*?)</title>', t, re.S|re.I)
    if not m: continue
    title = re.sub(r'<[^>]+>','',m.group(1)).strip()
    lens.append(len(title))
    if len(title) < 50: short.append((slug, len(title), title))
    if len(title) > 60: long.append((slug, len(title), title))

print("title len: min", min(lens), "max", max(lens), "avg", round(sum(lens)/len(lens),1))
print("titles <50:", len(short))
for s in short[:15]: print("  ", s)
print("titles >60:", len(long))
for s in long[:15]: print("  ", s)

# 2) homepage JSON-LD url/logo double-slash check
with open('search-index.json', encoding='utf-8', errors='replace') as f:
    idxh = json.load(f)
# homepage json-ld is inline; fetch homepage html instead
status, html = fetch("https://5cd66aa1.knox-demand.pages.dev/")
t = html.decode('utf-8','replace')
for m in re.finditer(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', t, re.S|re.I):
    blob = m.group(1)
    if 'url' in blob and 'https://https://' in blob:
        print("HOMEPAGE JSON-LD: DOUBLE https:// URL FOUND (wrong domain):", blob[:400])
