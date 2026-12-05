import re, urllib.request, concurrent.futures
BASE="https://5cd66aa1.knox-demand.pages.dev"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
slugs=["index.html","page01-afford.html","page02-preapproval.html","page03-leaky-faucet.html","page04-hvac-filter.html","page05-unclog-sink.html","page06-electrical.html","page07-toilet.html","page09-hvac-system.html","page10-roof-gut.html","page17-bathroom-sink.html"]
def get(s):
    html=urllib.request.urlopen(urllib.request.Request(BASE+"/"+s, headers={"User-Agent":UA}), timeout=30).read().decode("utf-8","replace")
    head=html.split("</head>")[0]
    lines=[l.strip() for l in head.splitlines() if "description" in l.lower()]
    return s, lines
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
    for s, lines in ex.map(get, slugs):
        print("="*20, s)
        for l in lines[:4]: print("  ", l[:300])