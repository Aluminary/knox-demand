import re, urllib.request, hashlib
BASE = "https://5cd66aa1.knox-demand.pages.dev"
for slug in ["index.html", "page01-afford.html", "page02-preapproval.html", "page08-", "page15-checklist.html"]:
    try:
        req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0 audit"})
        b = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
        metas = re.findall(r'<meta[^>]*name=["\']description["\'][^>]*>', b, re.I)
        title = re.search(r"<title>(.*?)</title>", b, re.S | re.I)
        print(slug, "len", len(b), "desc", bool(metas), "title", (title.group(1)[:60] if title else None))
        if not metas and slug != "page08-":
            print("   head:", b[:900].replace("\n", " ")[:900])
    except Exception as e:
        print(slug, "ERR", e)