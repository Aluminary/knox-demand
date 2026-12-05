import urllib.request, urllib.error, re, json, hashlib

HOST = "https://5cd66aa1.knox-demand.pages.dev"

def get(url, timeout=30):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), b""
    except Exception as e:
        return -1, str(e), b""

print("=== robots.txt / sitemap.xml on 5cd66aa1 ===")
for path in ["/robots.txt", "/sitemap.xml"]:
    st, ct, body = get(HOST + path)
    head = body[:120].decode("utf-8", "replace").replace("\n", " ")
    print(f"{path}: http={st} type={ct} bytes={len(body)}")
    print(f"   starts: {head[:110]}")

print("\n=== pages not in search-index (5cd66aa1) ===")
home = None
st, ct, body = get(HOST + "/")
home = hashlib.md5(body).hexdigest()
print("homepage md5:", home)

for slug in ["about.html", "glossary.html", "search.html", "page08-electrical.html",
             "dummy_check.html", "live_home.html", "live_p01.html", "live_page01.html",
             "live_p03.html", "live_p19.html",
             "page500-story-home-journey.html.html", "page501-story-home-fixes-planting.html.html"]:
    st, ct, body = get(HOST + "/" + slug)
    md5 = hashlib.md5(body).hexdigest() if body else ""
    t = re.search(rb"<title>(.*?)</title>", body, re.S | re.I)
    title = re.sub(rb"\s+", b" ", t.group(1)).decode("utf-8", "replace").strip() if t else ""
    print(f"{st} {slug:48s} bytes={len(body):6d} sameAsHome={md5 == home} | {title[:60]}")