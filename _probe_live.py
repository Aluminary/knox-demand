import urllib.request, json, sys

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

def get(path, timeout=30):
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return None, str(e).encode()

if __name__ == "__main__":
    for p in ["/sitemap.xml", "/robots.txt", "/search-index.json", "/"]:
        s, b = get(p)
        if isinstance(b, bytes):
            print(p, "status=", s, "bytes=", len(b))
        else:
            print(p, s, b[:200])
        if p == "/sitemap.xml" and isinstance(b, bytes):
            print("  head:", b[:300])