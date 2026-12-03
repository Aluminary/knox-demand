import urllib.request, urllib.error
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
url = "https://5cd66aa1.knox-demand.pages.dev/page01-afford.html"
req = urllib.request.Request(url, headers={"User-Agent": UA})
try:
    with urllib.request.urlopen(req, timeout=20) as r:
        print("final status:", r.status, "| final url:", r.geturl()[:80])
except urllib.error.HTTPError as e:
    print("HTTPError:", e.code, e.geturl()[:80])
except Exception as e:
    print("ERR:", type(e).__name__, e)
