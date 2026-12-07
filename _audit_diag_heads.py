import requests, re, json
from bs4 import BeautifulSoup
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
BASE="https://5cd66aa1.knox-demand.pages.dev"

def head_snippet(path, n=1800):
    r=requests.get(BASE+path, timeout=30, headers=UA)
    t=r.text
    # cut at end of head
    m=re.search(r"</head>", t, re.I)
    return t[:m.end() if m else n]

for p in ["/page01-afford.html", "/page06-electrical.html", "/page19-bed-bug-bites.html", "/page20-toddler-bed.html", "/search.html"]:
    print("="*90)
    print(p)
    print(head_snippet(p))
