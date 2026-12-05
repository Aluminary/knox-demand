import urllib.request, re
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
for path in ["/", "/page01-afford", "/page100_appliances-appliance-repairs-near-me", "/about.html", "/search.html", "/sitemap.xml", "/robots.txt"]:
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev" + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode("utf-8", "replace")
            print("==", path, r.status, r.headers.get("Content-Type"), "x-robots:", r.headers.get("X-Robots-Tag"))
            print("  meta robots:", re.findall(r'<meta name="robots"[^>]*>', body)[:1])
            print("  canonical:", re.findall(r'<link rel="canonical"[^>]*>', body)[:1])
            print("  title:", re.findall(r"<title>(.*?)</title>", body, re.S)[:1])
    except Exception as e:
        print("==", path, "ERR", e)