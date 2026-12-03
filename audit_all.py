import json, re, urllib.request, time, html as h

URL = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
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

def extract_tags(html_text, tag, attr=None, group=None):
    results = []
    if group:
        pattern = re.compile(r'<' + tag + r'[^>]*>(.*?)</' + tag + r'>', re.S | re.I)
    else:
        pattern = re.compile(r'<' + tag + r'[^>]*>', re.I)
    for m in pattern.finditer(html_text):
        if group:
            results.append(h.unescape(re.search(group, m.group(1)).group(1) if re.search(group, m.group(1)) else ""))
        else:
            results.append(h.unescape(m.group(0)))
    return results

def main():
    with open("si.json") as f:
        pages = json.load(f)["pages"]
    print(f"Total pages to audit: {len(pages)}")

    hdr = f"{'Page':<45s} {'HTTP':>4s} {'Title':<40s} {'H1':<35s} {'Meta':<40s} {'Schema':<6s} Status"
    print(hdr)
    print("-" * 180)

    results = []
    for p in pages:
        slug = p["slug"]
        path = slug[:-5] if slug.endswith(".html") else slug
        url = URL + "/" + path
        try:
            st, body = fetch(url)
            text = body.decode("utf-8", errors="replace")

            title = extract_meta(text, 'name="title"') or extract_meta(text, 'title')
            h1s = extract_tags(text, 'h1', group='.*?>(.*?)<')
            title2 = extract_meta(text, 'name="title"')
            if not title2 and re.search(r'<title>', text, re.I):
                m = re.search(r'<title[^>]*>(.*?)</title>', text, re.I)
                title2 = h.unescape(m.group(1).strip()) if m else ""
            h1 = h1s[0] if h1s else ""
            meta = extract_meta(text, 'name="description"')
            schema = extract_meta(text, 'application/ld+json')
            if schema:
                schema = "Y" if schema.strip() else "n"
            else:
                schema = "n"
            canonical = extract_meta(text, 'rel="canonical"', attr='href')
            if canonical and not canonical.startswith("http"):
                canonical = URL + canonical

            results.append((slug, st, title2, h1, meta, schema, canonical))
        except Exception as e:
            results.append((slug, "ERR", str(e), "", "", "", ""))

    # Print summary per page
    for slug, st, title, h1, meta, schema, canonical in results:
        status = "OK" if st == 200 and schema == "Y" else "ISSUE"
        print(f"{slug:<45s} {str(st):>4s} {title[:38]:<40s} {h1[:33]:<35s} {meta[:38]:<40s} {schema:<6s} {status}")

    # Count stats
    ok = sum(1 for r in results if r[1] == 200 and r[5] == "Y")
    bad = len(results) - ok
    print(f"\nTotal: {len(results)} | 200+Schema: {ok} | Issues: {bad}")
    print("Slugs not ending in .html:", [r[0] for r in results if not r[0].endswith('.html')])

if __name__ == "__main__":
    main()
