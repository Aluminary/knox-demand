import json, re, csv, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = "https://5cd66aa1.knox-demand.pages.dev"
INDEX = ".audit_scratch/search-index.json"

def fetch(slug, use_html_ext):
    # slug e.g. 'page01-afford.html' -> live url without .html
    name = slug[:-5] if slug.endswith('.html') else slug
    url = ROOT + "/" + name
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            status = r.status
            body = r.read().decode('utf-8','replace')
            final = r.geturl()
            # strip redirects: final may differ
            return dict(slug=slug, status=status, final=final, body=body, err=None)
    except urllib.error.HTTPError as e:
        try: body = e.read().decode('utf-8','replace')
        except: body = ""
        return dict(slug=slug, status=e.code, final=url, body=body, err=str(e))
    except Exception as e:
        return dict(slug=slug, status=None, final=url, body="", err=str(e))

def parse_html(body):
    res = {"title":None,"h1":None,"meta_desc":None,"schema":None,"schema_count":0}
    t = re.search(r'<title>(.*?)</title>', body, re.I|re.S)
    if t: res["title"] = t.group(1).strip()
    h = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.I|re.S)
    if h: res["h1"] = re.sub(r'<[^>]+>','',h.group(1)).strip()
    m = re.search(r'<meta[^>]*name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', body, re.I)
    if m: res["meta_desc"] = m.group(1).strip()
    # json-ld blocks
    blocks = re.findall(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', body, re.I|re.S)
    res["schema_count"] = len(blocks)
    for b in blocks:
        try:
            obj = json.loads(b.strip())
            res["schema"] = obj
            break
        except Exception:
            continue
    return res

def main():
    idx = json.load(open(INDEX))
    pages = idx["pages"]
    print("total index pages:", len(pages))
    results = []
    with ThreadPoolExecutor(max_workers=48) as ex:
        futs = {ex.submit(fetch, p["slug"], False): p for p in pages}
        for f in as_completed(futs):
            p = futs[f]
            try:
                r = f.result()
            except Exception as e:
                r = dict(slug=p["slug"], status=None, final=ROOT, body="", err=str(e))
            r.update(parse_html(r["body"]))
            r["title"] = (r.get("title") or "").strip()
            r["h1"] = (r.get("h1") or "").strip()
            r["meta_desc"] = (r.get("meta_desc") or "").strip()
            results.append(r)
    # save
    with open(".audit_scratch/results.json","w") as fh:
        json.dump(results, fh, ensure_ascii=False)
    # summary
    ok = sum(1 for r in results if r["status"]==200)
    bad = [r for r in results if r["status"]!=200]
    print("HTTP200:", ok, " non-200:", len(bad))
    for r in bad[:30]:
        print("BAD", r["slug"], r["status"], r.get("err") or "")
    # title/meta/h1/schema checks among 200s
    with200 = [r for r in results if r["status"]==200]
    print("with-200 missing title:", sum(1 for r in with200 if not r["title"]))
    print("with-200 missing meta:", sum(1 for r in with200 if not r["meta_desc"]))
    print("with-200 missing h1:", sum(1 for r in with200 if not r["h1"]))
    print("with-200 no schema:", sum(1 for r in with200 if r["schema_count"]==0))
    print("with-200 has schema:", sum(1 for r in with200 if r["schema_count"]>0))
    print("total results saved:", len(results))

main()
