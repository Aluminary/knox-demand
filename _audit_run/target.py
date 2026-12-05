import urllib.request, json, re

def get(u, t=30):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=t) as r:
        return r.status, r.headers.get("Content-Type", ""), r.read()

print("=== 3cae537a search-index.json ===")
st, ct, b = get("https://3cae537a.knox-demand.pages.dev/search-index.json")
print("status", st, ct, len(b), "bytes")
try:
    d = json.loads(b)
    pages = d.get("pages", [])
    print("entries:", len(pages))
    slugs = [p.get("slug") for p in pages]
    print("unique:", len(set(slugs)))
    for probe in ["about.html", "glossary.html", "page08-electrical.html", "search.html", "index.html"]:
        print(f"  {probe:26s} in index: {probe in slugs}")
except Exception as e:
    print("parse error:", e, b[:200])

print("\n=== 3cae537a page-level check ===")
for slug in ["page01-afford.html", "about.html", "glossary.html", "page08-electrical.html"]:
    st, ct, b = get(f"https://3cae537a.knox-demand.pages.dev/{slug}")
    h = b.decode("utf-8", "replace")
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    t = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    m = re.findall(r'<meta\s+name="description"\s+content="(.*?)"', h, re.S | re.I)
    canon = re.findall(r'rel="canonical"[^>]*href="([^"]+)"', h, re.I)
    ld = len(re.findall(r"application/ld\+json", h, re.I))
    print(f"  {slug:26s} {st} tlen={len(t):3d} meta={len(m)}{('('+str(len(m[0]))+')') if m else ''} ld={ld} canon={len(canon)} | {t[:55]}")

print("\n=== 3cae537a robots/sitemap ===")
for p in ["/robots.txt", "/sitemap.xml"]:
    st, ct, b = get(f"https://3cae537a.knox-demand.pages.dev{p}")
    print(f"  {p}: {st} {ct} {len(b)}B head={b[:60]!r}")