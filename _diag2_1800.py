import re, json, requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36"}
BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path, raw=False):
    try:
        r = requests.get(BASE + path, timeout=30, headers=UA)
        return r.status_code, (r.text if not raw else r.content)
    except Exception as e:
        return "ERR", str(e)

for p in ["/page01-afford", "/about.html", "/glossary.html", "/index.html", "/search-index.json", "/robots.txt", "/sitemap.xml"]:
    st, body = get(p, raw=True)
    if isinstance(body, bytes):
        print("=" * 90)
        print(p, "HTTP", st, "ctype", get(p)[0], "bytes", len(body))
        print(body[:300])
    else:
        print("=" * 90)
        print(p, "HTTP", st, "len", len(body))
        t = re.search(r"<title>(.*?)</title>", body, re.S)
        h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", body, re.S)
        meta = re.search(r'<meta name="description" content="(.*?)"', body, re.S)
        print("TITLE:", (t.group(1).strip() if t else None))
        print("META:", (meta.group(1)[:150] if meta else None))
        print("H1:", [re.sub(r"\s+", " ", re.sub("<[^>]+>", "", h)).strip()[:100] for h in h1])
        ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S)
        print("LD blocks:", len(ld))
        if ld:
            print("LD head:", ld[0].strip()[:400].replace("\n", " "))