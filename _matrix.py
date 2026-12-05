import urllib.request, re, json

DEPS = ["5cd66aa1", "e70725fe", "49ac77ed", "a2d8cfc8", "01fc8521"]
PATHS = ["/", "/page01-afford", "/page08-electrical", "/about.html", "/glossary.html", "/search", "/page99_repair-service-repair-services"]

def clean(s):
    if not s: return ""
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def fetch(h, p):
    url = f"https://{h}.knox-demand.pages.dev{p}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 SEO-Audit/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            html = r.read(300000).decode("utf-8", "replace")
            t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
            return r.getcode(), len(html), clean(t.group(1))[:70] if t else None, clean(h1.group(1))[:70] if h1 else None
    except Exception as e:
        return None, 0, "ERR: " + str(e)[:80], None

for d in DEPS:
    print("=====", d)
    for p in PATHS:
        code, size, title, h1 = fetch(d, p)
        print(f"{p:55} {code} {size:6} | {title} | {h1}")
