import json, re, urllib.request, time, html as h
from concurrent.futures import ThreadPoolExecutor, as_completed

URL = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
THREADS = 20

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.status, r.read()

def extract_meta(html_text, tag, attr=None):
    pattern = re.compile(r'<meta[^>]+' + tag + r'[^>]*>', re.I)
    for m in pattern.finditer(html_text):
        tag_str = m.group(0)
        if attr:
            m2 = re.search(attr + r'\s*=\s*["\']([^"\']+)["\']', tag_str, re.I)
            if m2:
                return m2.group(1)
        else:
            content_m = re.search(r'content\s*=\s*["\']([^"\']+)["\']', tag_str, re.I)
            if content_m:
                return content_m.group(1)
    return None

def extract_tags(html_text, tag, group):
    results = []
    pattern = re.compile(r'<' + tag + r'[^>]*>(.*?)</' + tag + r'>', re.S | re.I)
    for m in pattern.finditer(html_text):
        g = re.search(group, m.group(1))
        results.append(h.unescape(g.group(1)) if g else "")
    return results

def check_page(slug):
    path = slug[:-5] if slug.endswith(".html") else slug
    url = URL + "/" + path
    try:
        st, body = fetch(url)
        text = body.decode("utf-8", errors="replace")
        title = extract_meta(text, 'name="title"')
        if not title:
            m = re.search(r'<title[^>]*>(.*?)</title>', text, re.I)
            title = h.unescape(m.group(1).strip()) if m else ""
        h1s = extract_tags(text, 'h1', r'.*?>(.*?)<')
        h1 = h1s[0] if h1s else ""
        meta = extract_meta(text, 'name="description"')
        schema = extract_meta(text, 'application/ld+json')
        schema = "Y" if schema and schema.strip() else "n"
        canonical = extract_meta(text, 'rel="canonical"', attr='href')
        return (slug, st, title[:60], h1[:40], meta[:40], schema, canonical or "")
    except Exception as e:
        return (slug, "ERR", "", "", "", "", str(e)[:40])

def main():
    with open("si.json") as f:
        pages = json.load(f)["pages"]
    slugs = [p["slug"] for p in pages]
    print(f"Auditing {len(slugs)} pages (20 threads)...")

    results = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=THREADS) as ex:
        futs = {ex.submit(check_page, s): s for s in slugs}
        for f in as_completed(futs):
            results.append(f.result())
    print(f"Done in {time.time()-t0:.1f}s")

    hdr = f"{'Page':<45s} {'HTTP':>5s} {'Title':<42s} {'H1':<38s} {'Meta':<40s} {'Schema':<6s} Canonical"
    print(hdr)
    print("-" * 190)
    for slug, st, title, h1, meta, schema, canon in results:
        status = "OK" if st == 200 and schema == "Y" and canon else "CHECK"
        print(f"{slug:<45s} {str(st):>5s} {title:<42s} {h1:<38s} {meta:<40s} {schema:<6s} {canon[:50]} {status}")

    ok = sum(1 for r in results if r[1] == 200 and r[5] == "Y" and r[6])
    print(f"\nTotal: {len(results)} | OK (200+Schema+Canonical): {ok} | Check: {len(results)-ok}")

if __name__ == "__main__":
    main()
