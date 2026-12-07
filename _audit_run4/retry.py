import urllib.request, time

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for i in range(3):
    try:
        req = urllib.request.Request(BASE + "/page01-afford.html", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            print("ok", r.status, len(r.read()))
            break
    except Exception as e:
        print("fail", i, type(e).__name__, e)
        time.sleep(3)