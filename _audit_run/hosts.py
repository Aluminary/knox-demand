import urllib.request, re, sys

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return -1, str(e)

for slug in ["page01-afford.html", "about.html", "glossary.html", "page08-electrical.html"]:
    for host in ["5cd66aa1", "e70725fe", "3cae537a"]:
        url = f"https://{host}.knox-demand.pages.dev/{slug}"
        st, body = get(url)
        if st != 200:
            print(f"{host:10s} {slug:24s} -> {st}")
            continue
        t = re.search(r"<title>(.*?)</title>", body, re.S | re.I)
        m = re.findall(r'<meta\s+name="description"\s+content="(.*?)"', body, re.S | re.I)
        h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
        ld = len(re.findall(r"application/ld\+json", body, re.I))
        print(f"{host:10s} {slug:24s} titlelen={len(t.group(1).strip()) if t else 0:3d} "
              f"meta={len(m)} metaDescLen={len(m[0]) if m else 0:3d} h1={len(h1)} ld={ld} "
              f"| {t.group(1).strip()[:60] if t else ''}")
    print()