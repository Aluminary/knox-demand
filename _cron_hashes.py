import urllib.request, json
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
for h in ["5cd66aa1","a2d8cfc8","e70725fe"]:
    base=f"https://{h}.knox-demand.pages.dev"
    try:
        r=urllib.request.urlopen(urllib.request.Request(base+"/", headers={"User-Agent":UA}), timeout=20)
        body=r.read(200000).decode("utf-8","replace")
        si=json.load(urllib.request.urlopen(urllib.request.Request(base+"/search-index.json", headers={"User-Agent":UA}), timeout=20))
        print(h, r.status, "x-robots:", r.headers.get("x-robots-tag"), "size:", len(body), "index pages:", len(si.get("pages",[])))
    except Exception as e:
        print(h, "ERR", repr(e))