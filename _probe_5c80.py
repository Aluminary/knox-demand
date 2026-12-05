import urllib.request, re

DEPS = ["5c8052c7", "5cd66aa1"]
PATHS = ["/", "/page01-afford", "/page08-electrical", "/about.html", "/glossary.html", "/search"]

def clean(s):
    if not s: return ""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()

for d in DEPS:
    print("=====", d)
    for p in PATHS:
        try:
            req = urllib.request.Request(f"https://{d}.knox-demand.pages.dev{p}", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                html = r.read(200000).decode("utf-8", "replace")
                t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
                h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
                print(f"{p:40} {r.getcode()} {len(html):6} | {clean(t.group(1))[:70] if t else None} | {clean(h1.group(1))[:60] if h1 else None}")
        except Exception as e:
            print(f"{p:40} ERR {str(e)[:80]}")
