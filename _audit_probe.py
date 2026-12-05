import urllib.request, re, json

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, "", str(e)

for path in ["/page01-afford.html", "/page01-afford", "/about.html", "/about", "/glossary.html", "/search.html", "/robots.txt", "/sitemap.xml"]:
    st, final, body = get(path)
    print("==", path, st, "final=", final[:120], "len=", len(body))
    if path in ("/robots.txt", "/sitemap.xml"):
        print(body[:200].replace("\n", " "))
    else:
        m = re.search(r"<title>(.*?)</title>", body, re.S)
        print("title:", (m.group(1).strip()[:120] if m else None))
        print("canonical:", re.search(r'<link rel="canonical"[^>]*>', body).group(0) if re.search(r'<link rel="canonical"[^>]*>', body) else None)
        print("h1 count:", len(re.findall(r"<h1", body, re.I)))
        print("ld blocks:", len(re.findall(r'application/ld\+json', body)))
        print("bad host count:", body.count("https://https://"))