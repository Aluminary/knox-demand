import json, urllib.request, urllib.error, re
from concurrent.futures import ThreadPoolExecutor, as_completed

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
BASE = "https://5cd66aa1.knox-demand.pages.dev"
TIMEOUT = 20
CHUNK = 40

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return None, str(e).encode()

def parse_html(html_bytes):
    html = html_bytes.decode("utf-8", "ignore")
    res = {"http": 200, "title": "", "meta_description": "", "h1": "", "jsonld_present": 0, "jsonld_types": [], "meta_description_found": False, "meta_description_raw": ""}
    m = re.search(r"<title>(.*?)</title>", html, re.S)
    if m: res["title"] = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    # find meta description (allow both <meta name=...> and broken name="description">)
    m = re.search(r'<meta\s+name="description"\s+content="(.*?)"', html, re.S)
    if m:
        res["meta_description"] = m.group(1).strip()
        res["meta_description_found"] = True
    else:
        # try broken tag: name="description" content="...">
        m2 = re.search(r'name="description"\s+content="(.*?)"', html, re.S)
        if m2:
            res["meta_description"] = m2.group(1).strip()
            res["meta_description_found"] = True
            res["meta_description_raw"] = "MALFORMED (missing <meta)"
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    if m: res["h1"] = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    ld = re.findall(r"<script type=\"application/ld\+json\">(.*?)</script>", html, re.S)
    for l in ld:
        res["jsonld_present"] += 1
        try:
            obj = json.loads(l)
            t = obj.get("@type", [])
            res["jsonld_types"].append(t if isinstance(t, str) else str(t))
        except Exception:
            pass
    body = re.search(r"<body[^>]*>(.*?)</body>", html, re.S)
    if body:
        b = body.group(1)
        m = re.search(r"<h1[^>]*>(.*?)</h1>", b, re.S)
        if m: res["h1"] = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        res["body_h1"] = len(re.findall(r"<h1", b))
    return res

with open("content/search_index_slugs.txt") as f:
    slugs = [l.strip() for l in f if l.strip()]
print("TOTAL:", len(slugs))

rows = [None] * len(slugs)
def do_one(i, slug):
    url = BASE + "/" + slug
    status, data = fetch(url)
    meta = {"slug": slug, "http": status}
    if isinstance(data, bytes) and status == 200:
        meta.update(parse_html(data))
    rows[i] = meta
    if (i + 1) % CHUNK == 0:
        json.dump(rows, open("content/audit_rows2.json", "w"))
        print(f"  [{i+1}/{len(slugs)}] saved", flush=True)

with ThreadPoolExecutor(max_workers=6) as ex:
    futs = {ex.submit(do_one, i, s): i for i, s in enumerate(slugs)}
    for fut in as_completed(futs):
        fut.result()
json.dump(rows, open("content/audit_rows2.json", "w"))
print("DONE saved rows:", len(rows))
ok = sum(1 for r in rows if r["http"] == 200)
print("HTTP 200:", ok, "of", len(rows))

# Analysis
print("\n=== Meta description analysis ===")
found = [r for r in rows if r["http"] == 200 and r.get("meta_description_found")]
print("pages WITH meta desc:", len(found), "of", sum(1 for r in rows if r["http"]==200))
print("pages WITHOUT meta desc:", len(rows) - len(found) - sum(1 for r in rows if r["http"]!=200))
malformed = [r["slug"] for r in rows if r.get("meta_description_found") and r.get("meta_description_raw")]
print("MALFORMED meta tags:", malformed)

print("\n=== Title length stats ===")
lens = [len(r["title"]) for r in rows if r["title"]]
print("min", min(lens), "max", max(lens), "avg", round(sum(lens)/len(lens),1))

print("\n=== Meta desc length stats (found) ===")
md = [len(r["meta_description"]) for r in found]
print("min", min(md), "max", max(md), "avg", round(sum(md)/len(md),1))

print("\n--- All pages summary (sample) ---")
for r in sorted(rows, key=lambda x: x["slug"]):
    if r["http"] != 200:
        print(f"{r['slug']} | HTTP {r['http']} | no title | H1={r['h1'][:30] if r['h1'] else 'NONE'} | meta={len(r.get('meta_description',''))} | schema={r['jsonld_present']} | {r.get('meta_description_raw','')}")
