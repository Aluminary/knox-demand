import urllib.request, re
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
for host in ["e70725fe", "5cd66aa1"]:
    print("=====", host)
    for path in ["/", "/page01-afford", "/page100_appliances-appliance-repairs-near-me", "/page19-bed-bug-bites", "/about.html", "/robots.txt", "/sitemap.xml"]:
        req = urllib.request.Request(f"https://{host}.knox-demand.pages.dev{path}", headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                body = r.read().decode("utf-8", "replace")
                title = re.search(r"<title>(.*?)</title>", body, re.S)
                meta = re.search(r'<meta name="description"[^>]*>', body)
                ld = re.findall(r'"@type":\s*"([^"]+)"', body)
                print(f"{path:60s} {r.status} {len(body):6d} | {(title.group(1).strip()[:70] if title else '')!r} | meta={bool(meta)} ld={sorted(set(ld))}")
        except Exception as e:
            print(path, "ERR", e)