import json, re, urllib.request, urllib.error

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}

def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read() if e.fp else b""
    except Exception as e:
        return None, str(e).encode()

def clean(s):
    return re.sub(r'<[^>]+>', '', s).strip()

def parse_html(html):
    title = ""
    m = re.search(r'<title>(.*?)</title>', html, re.S|re.I)
    if m: title = clean(m.group(1))
    h1 = ""
    ms = re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.S|re.I)
    if ms: h1 = clean(ms[0])
    desc = ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)', html, re.I)
    if m: desc = m.group(1).strip()
    schema = 0
    for sm in re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S|re.I):
        try:
            json.loads(sm); schema = 1
        except Exception:
            pass
    return title, h1, desc, schema

with open('search-index.json', encoding='utf-8', errors='replace') as f:
    idx = json.load(f)
pages = idx.get('pages', [])
slugs = [p.get('slug') for p in pages if p.get('slug')]

rows = []
for slug in slugs:
    status, html = fetch(BASE + "/" + slug.lstrip("/"))
    if status == 200 and isinstance(html, bytes):
        try:
            html = html.decode('utf-8', errors='replace')
        except Exception:
            pass
        title, h1, desc, schema = parse_html(html)
    else:
        title, h1, desc, schema = "", "", "", 0
    meta = "OK" if desc else "MISSING"
    schema_s = "OK" if schema else "MISSING"
    status_s = "OK" if status == 200 else "HTTP_%s" % status
    rows.append((slug, status, title, h1, meta, schema_s, status_s))

with open('final_report.tsv','w') as f:
    f.write("Page\tHTTP\tTitle\tH1\tMeta\tSchema\tStatus\n")
    for r in rows:
        f.write("\t".join(str(x) for x in r)+"\n")

print("rows:", len(rows))
print("HTTP200:", sum(1 for r in rows if r[1]==200))
print("meta missing:", sum(1 for r in rows if r[4]=="MISSING"), [r[0] for r in rows if r[4]=="MISSING"])
print("schema missing:", sum(1 for r in rows if r[5]=="MISSING"))
print("h1 missing:", sum(1 for r in rows if r[3]==""))
print("non-200:", sum(1 for r in rows if r[6]!="OK"))
print("written final_report.tsv")
