import json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor

import urllib.request, urllib.error

root = r"C:\Users\Nathans first comput\knox"
base = "https://5cd66aa1.knox-demand.pages.dev"

d = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
pages = d["pages"]
slugs = [p["slug"] for p in pages]

# local file check
missing_local = [s for s in slugs if not os.path.exists(os.path.join(root, s))]
print("local files checked:", len(slugs), "missing:", len(missing_local))
if missing_local:
    print("  examples:", missing_local[:10])


def fetch(slug):
    url = f"{base}/{slug}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            html = r.read().decode("utf-8", "ignore")
            return slug, r.status, html
    except urllib.error.HTTPError as e:
        return slug, e.code, ""
    except Exception as e:
        return slug, 0, str(e)


def audit(slug, status, html):
    if status != 200:
        return dict(slug=slug, status=status, title="", h1="", meta="", schema=0, og=0, err="http%d" % status)
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']', html, re.S | re.I)
    meta = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    h1 = re.sub(r"<[^>]+>", " ", m.group(1)) if m else ""
    h1 = re.sub(r"\s+", " ", h1).strip()
    schema = len(re.findall(r'application/ld\+json', html, re.I))
    og = len(re.findall(r'property=["\']og:', html, re.I))
    return dict(slug=slug, status=status, title=title, h1=h1, meta=meta, schema=schema, og=og, err="")


t0 = time.time()
results = {}
with ThreadPoolExecutor(max_workers=24) as ex:
    for i, (slug, status, html) in enumerate(ex.map(fetch, slugs), 1):
        results[slug] = audit(slug, status, html)
        if i % 100 == 0:
            print("  fetched", i, "/", len(slugs), "%.1fs" % (time.time() - t0))

print("done in %.1fs" % (time.time() - t0))
with open(os.path.join(root, "_audit_5cd_dec06.tsv"), "w", encoding="utf-8") as f:
    f.write("slug\tstatus\ttitle_len\ttitle\th1\tmeta_len\tschema\thr1\tog\terr\n")
    for s in slugs:
        r = results[s]
        f.write("\t".join(str(x).replace("\t", " ") for x in [
            s, r["status"], len(r["title"]), r["title"], r["h1"][:300], len(r["meta"]), r["schema"],
            1 if r["h1"] else 0, r["og"], r["err"]]) + "\n")

# summary
bad_status = [s for s in slugs if results[s]["status"] != 200]
no_title = [s for s in slugs if not results[s]["title"]]
short_title = [s for s in slugs if 0 < len(results[s]["title"]) < 30 or len(results[s]["title"]) > 65]
no_meta = [s for s in slugs if len(results[s]["meta"]) < 100]
long_meta = [s for s in slugs if len(results[s]["meta"]) > 165]
no_h1 = [s for s in slugs if not results[s]["h1"]]
no_schema = [s for s in slugs if results[s]["schema"] == 0]
no_og = [s for s in slugs if results[s]["og"] == 0]

print("\n=== SUMMARY (692 pages in search index) ===")
print("non-200:", len(bad_status), bad_status[:10])
print("no title:", len(no_title), no_title[:10])
print("title out of 30-65 chars:", len(short_title), short_title[:10])
print("meta <100 chars:", len(no_meta), no_meta[:10])
print("meta >165 chars:", len(long_meta), long_meta[:10])
print("no H1:", len(no_h1), no_h1[:10])
print("no JSON-LD:", len(no_schema), no_schema[:10])
print("no OG:", len(no_og), no_og[:10])
