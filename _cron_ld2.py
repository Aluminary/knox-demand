import re, urllib.request
BASE="https://5cd66aa1.knox-demand.pages.dev"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
for slug in ["page06-electrical.html","page01-afford.html"]:
    html=urllib.request.urlopen(urllib.request.Request(BASE+"/"+slug, headers={"User-Agent":UA}), timeout=30).read().decode("utf-8","replace")
    print("="*30, slug)
    print(html[:1200])
    print("...LD...")
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S|re.I):
        print(b[:1500])
        print("---")