import json, re, urllib.request, urllib.error, concurrent.futures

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

# Precompile regex
title_re = re.compile(r'<title>(.*?)</title>', re.S)
desc_re = re.compile(r'<meta name="description" content="(.*?)"', re.S)
h1_re = re.compile(r'<h1[^>]*>(.*?)</h1>', re.S)
schema_re = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)

results = []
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
    for f in concurrent.futures.as_completed(futs):
        res = f.result()
        results.append(res)

# Summary
no_desc = [r[0] for r in results if not r[3]]
no_h1 = [r[0] for r in results if not r[4]]
no_schema = [r[0] for r in results if not r[5]]
no_http = [r[0] for r in results if r[1] != 200]
print("TOTAL:", len(results))
print("NON_200:", len(no_http), no_http[:10])
print("NO_META_DESC:", len(no_desc), no_desc[:10])
print("NO_H1:", len(no_h1), no_h1[:10])
print("NO_SCHEMA:", len(no_schema), no_schema[:10])

# Title length analysis
short_titles = [(r[0], r[2]) for r in results if r[2] and len(r[2]) < 50]
print("TITLES_SHORT_LESS_50:", len(short_titles))
for s, t in short_titles[:15]:
    print("   ", s, "-", len(t), repr(t[:60]))

# Meta description word count
import statistics
desc_lens = [len(r[3].split()) for r in results if r[3]]
print("META_DESC_WORDS: count=%d min=%d max=%d mean=%.1f" % (len(desc_lens), min(desc_lens), max(desc_lens), statistics.mean(desc_lens)))
short_descs = [(r[0], r[3]) for r in results if r[3] and len(r[3].split()) < 10]
print("META_DESC_SHORT_KEEP:", len(short_descs))
for s, d in short_descs[:15]:
    print("   ", s, "-", len(d.split()), repr(d[:80]))
