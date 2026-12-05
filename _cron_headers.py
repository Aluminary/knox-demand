import urllib.request, re
BASE="https://5cd66aa1.knox-demand.pages.dev"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
def head(path):
    req=urllib.request.Request(BASE+path, headers={"User-Agent":UA})
    try:
        r=urllib.request.urlopen(req, timeout=30)
        return r.status, dict(r.headers), r.read(200000).decode("utf-8","replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read(200000).decode("utf-8","replace")
for p in ["/","/page01-afford.html","/page01-afford","/search.html","/sitemap.xml","/robots.txt","/nonexistent-page-xyz.html","/style.css"]:
    st,h,body=head(p)
    xrobot=h.get("x-robots-tag")
    meta=re.search(r'<meta name="robots"[^>]*>', body, re.I)
    print(p, st, "x-robots-tag=", xrobot, "meta-robots=", meta.group(0)[:120] if meta else None)
    if p in ("/sitemap.xml","/robots.txt"):
        print("   body starts:", body[:120].replace("\n"," "))
print("\n-- headers / --")
st,h,body=head("/")
for k in ["server","cf-ray","content-type","x-robots-tag","link","location"]:
    if k in h: print(k, "=", h[k])