import urllib.request, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def head(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return dict(r.headers), r.read()
    except Exception as e:
        return {"error": str(e)}, b""

for p in ["/page01-afford.html", "/page06-electrical.html", "/page02-preapproval.html"]:
    h, data = head(p)
    print("\n=====", p, "bytes", len(data))
    for k in ["content-type", "age", "cache-control", "etag", "last-modified", "cf-cache-status", "server", "x-cache"]:
        if k in h:
            print(f"  {k}: {h[k]}")
    text = data.decode("utf-8", "replace")
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    print("  title:", (m.group(1).strip()[:100] if m else None))
    print("  meta desc present:", bool(re.search(r'name=["\']description["\']', text, re.I)))
    print("  og:desc present:", bool(re.search(r'og:description', text, re.I)))
    print("  bad host:", text.count("https://https://"))
    print("  canonical:", re.search(r'rel=["\']canonical["\'][^>]*', text, re.I).group(0)[:200] if re.search(r'rel=["\']canonical["\'][^>]*', text, re.I) else None)

# cache-busted fetch
req = urllib.request.Request(BASE + "/page01-afford.html?cb=202612061236", headers={"User-Agent": UA})
with urllib.request.urlopen(req, timeout=30) as r:
    data = r.read()
    print("\nCACHE-BUST page01 bytes", len(data), "cf-cache", r.headers.get("cf-cache-status"), "age", r.headers.get("age"))
    text = data.decode("utf-8", "replace")
    print("  meta desc present:", bool(re.search(r'name=["\']description["\']', text, re.I)))
    print("  title:", re.search(r"<title>(.*?)</title>", text, re.S).group(1).strip()[:100])
    print("  bad host:", text.count("https://https://"))