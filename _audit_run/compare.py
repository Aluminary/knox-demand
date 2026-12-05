import urllib.request, urllib.error, re, json

HOSTS = ["5cd66aa1", "3cae537a", "e70725fe"]
SLUG = "page01-afford.html"

def get(host, path, timeout=25):
    try:
        req = urllib.request.Request(f"https://{host}.knox-demand.pages.dev{path}",
                                     headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), ""
    except Exception as e:
        return -1, str(e), ""

for h in HOSTS:
    st, ct, html = get(h, "/" + SLUG)
    if st != 200:
        print(f"{h}: page01 -> {st} {ct}")
        continue
    t = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    t = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    m = re.findall(r'<meta\s+name="description"\s+content="(.*?)"', html, re.S | re.I)
    canon = re.findall(r'rel="canonical"[^>]*href="([^"]+)"', html, re.I) or \
            re.findall(r'href="([^"]+)"[^>]*rel="canonical"', html, re.I)
    print(f"\n{h}: status={st} type={ct}")
    print(f"  title({len(t)}): {t}")
    print(f"  meta desc: {len(m)} x {len(m[0]) if m else 0}")
    print(f"  canonical: {canon[:1]}")
    for p in ["/robots.txt", "/sitemap.xml"]:
        s2, c2, b2 = get(h, p)
        print(f"  {p}: {s2} {c2} {len(b2)}B  head={b2[:60]!r}")