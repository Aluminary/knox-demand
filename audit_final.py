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
    pattern = re.compile(r'<(?:meta|link)[^>]*' + re.escape(tag) + r'[^>]*>', re.I)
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

def extract_title(html_text):
    m = re.search(r'<title[^>]*>(.*?)</title>', html_text, re.S | re.I)
    if m:
        return h.unescape(m.group(1)).strip()
    return ""

def extract_h1(html_text):
    pattern = re.compile(r'<h1[^>]*>(.*?)</h1>', re.S | re.I)
    for m in pattern.finditer(html_text):
        inner = m.group(1)
        txt = re.sub(r'<[^>]+>', ' ', inner)
        txt = h.unescape(txt).strip()
        txt = re.sub(r'\s+', ' ', txt)
        if txt:
            return txt
    return ""

def has_schema(html_text):
    # script tag with application/ld+json
    if re.search(r'<script[^>]+application/ld\+json', html_text, re.I):
        return "Y"
    # meta tag with schema
    if re.search(r'<meta[^>]+schema\.org', html_text, re.I):
        return "Y"
    return "n"

def check_page(slug):
    path = slug[:-5] if slug.endswith(".html") else slug
    url = URL + "/" + path
    try:
        st, body = fetch(url)
        text = body.decode("utf-8", errors="replace")
        title = extract_title(text)
        h1 = extract_h1(text)
        meta = extract_meta(text, 'name="description"')
        schema = has_schema(text)
        canonical = extract_meta(text, 'rel="canonical"', attr='href')
        return (slug, st, title[:60], h1[:40], meta[:40] if meta else "", schema, canonical or "")
    except Exception as e:
        import traceback
        traceback.print_exc()
        return (slug, "ERR", "", "", "", "", str(e)[:60])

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
    n_ok = 0
    n_err = 0
    n_no_schema = 0
    for slug, st, title, h1, meta, schema, canon in results:
        if st == "ERR":
            n_err += 1
            print(f"{slug:<45s} ERR")
            continue
        status = "OK" if (st == 200 and schema == "Y" and canon) else "CHECK"
        if status == "OK":
            n_ok += 1
        if schema != "Y":
            n_no_schema += 1
        print(f"{slug:<45s} {str(st):>5s} {title:<42s} {h1:<38s} {meta:<40s} {schema:<6s} {canon[:50]} {status}")

    print(f"\nTotal: {len(results)} | OK: {n_ok} | ERR: {n_err} | NoSchema: {n_no_schema}")

if __name__ == "__main__":
    main()
