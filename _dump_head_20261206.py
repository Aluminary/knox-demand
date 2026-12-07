import urllib.request, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

for p in ["/page01-afford.html", "/page02-preapproval.html", "/page06-electrical.html"]:
    html = get(p)
    print("\n=====", p, "len", len(html))
    # print head up to first body
    head = html.split("</head>")[0]
    print(head[:4000])
    print("\n--- meta tags ---")
    for m in re.finditer(r"<meta[^>]*>", html, re.I):
        tag = m.group(0)
        if "description" in tag.lower() or "og:" in tag.lower():
            print(tag[:500])