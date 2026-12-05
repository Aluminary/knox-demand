import re, json, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return r.status, r.headers.get("Content-Type", ""), r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", "ERR"), "", ""

def desc(html):
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    return m.group(1).strip() if m else ""

def title(html):
    m = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

for h in ["5cd66aa1", "a2d8cfc8", "e70725fe"]:
    print("=" * 20, h)
    for path in ["", "page01-afford.html", "about.html", "glossary.html"]:
        st, ct, body = get(f"https://{h}.knox-demand.pages.dev/{path}")
        print(f"  {path or '/':28} {st} {ct.split(';')[0]:24} title={title(body)[:70]!r} desc={len(desc(body))}")

print("\n== a2d8cfc8 search index diff vs 5cd66aa1 ==")
_, _, a = get("https://a2d8cfc8.knox-demand.pages.dev/search-index.json")
_, _, b = get("https://5cd66aa1.knox-demand.pages.dev/search-index.json")
sa = {p["slug"] for p in json.loads(a)["pages"]}
sb = {p["slug"] for p in json.loads(b)["pages"]}
print("a2d8cfc8", len(sa), "5cd66aa1", len(sb), "only in a2d8cfc8:", len(sa - sb))
print(sorted(sa - sb)[:20])
print("only in 5cd66aa1:", len(sb - sa))