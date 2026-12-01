import json, re, urllib.request, urllib.error, concurrent.futures, statistics

BASE = "https://5cd66aa1.knox-demand.pages.dev"
INDEX = "knoxdemand/search-index.json"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return None, str(e)

with open(INDEX) as f:
    idx = json.load(f)["pages"]
slugs = [p.get("slug") for p in idx]

title_re = re.compile(r'<title>(.*?)</title>', re.S)
desc_re = re.compile(r'<meta name="description" content="(.*?)"', re.S)
h1_re = re.compile(r'<h1[^>]*>(.*?)</h1>', re.S)
schema_re = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)

def check(slug):
    st, body = fetch(BASE + "/" + slug)
    t = title_re.search(body)
    d = desc_re.search(body)
    h = h1_re.search(body)
    s = schema_re.findall(body)
    title = t.group(1).strip() if t else ""
    desc = d.group(1).strip() if d else ""
    h1 = h.group(1).strip() if h else ""
    has_schema = len(s) > 0
    return (slug, st, title, desc, h1, has_schema)

with concurrent.futures.ThreadPoolExecutor(max_workers=30) as ex:
    futs = {ex.submit(check, s): s for s in slugs}
    results = []
    for f in concurrent.futures.as_completed(futs):
        results.append(f.result())

# Title length analysis
titles_len = [(r[0], len(r[2])) for r in results if r[2]]
print("TITLE_LEN_DIST:")
for lo, hi in [(0,30),(30,35),(35,40),(40,45),(45,50),(50,55),(55,60),(60,100)]:
    c = sum(1 for _, l in titles_len if lo <= l < hi)
    print("   %3d-%3d chars: %d" % (lo, hi-1, c))

# Title over 60
long_t = [(s,l) for s,l in titles_len if l > 60]
print("TITLES_OVER_60:", len(long_t), long_t[:5])

# Meta desc character counts (those that have one)
desc_lens = [len(r[3]) for r in results if r[3]]
print("\nMETA_DESC_CHAR: count=%d min=%d max=%d mean=%.1f" % (len(desc_lens), min(desc_lens), max(desc_lens), statistics.mean(desc_lens)))
for lo, hi in [(0,100),(100,120),(120,140),(140,160),(160,300)]:
    c = sum(1 for l in desc_lens if lo <= l < hi)
    print("   chars %3d-%3d: %d" % (lo, hi-1, c))

# JSON-LD sample (Organization type, domain)
org_domains = set()
org_names = []
schema_blocks = {}
def check2(slug):
    st, body = fetch(BASE + "/" + slug)
    s = schema_re.findall(body)
    return s
with concurrent.futures.ThreadPoolExecutor(max_workers=30) as ex:
    futs = {ex.submit(check2, s): s for s in slugs}
    for f in concurrent.futures.as_completed(futs):
        blocks = f.result()
        if blocks:
            schema_blocks[futs[f]] = blocks[0]

org_count = 0
for slug, blk in schema_blocks.items():
    if "Organization" in blk or "Person" in blk:
        org_count += 1
        m = re.search(r'"url"\s*:\s*"([^"]+)"', blk)
        d = re.search(r'"description"\s*:\s*"([^"]+)"', blk)
        if m: org_domains.add(m.group(1))
        if d: org_names.append(d.group(1))
print("\nORG_PAGES:", org_count)
print("ORG_URLS:", sorted(org_domains)[:10])
print("ORG_DESCS:", org_names[:5])
