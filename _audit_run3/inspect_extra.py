import re, urllib.request
BASE = "https://5cd66aa1.knox-demand.pages.dev"
for slug in ["page100_exterior-exterior-repair-cost.html", "about.html", "glossary.html", "page08-electrical.html", "page04-hvac-filter.html"]:
    try:
        req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0 audit"})
        b = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    except Exception as e:
        print(slug, "ERR", e); continue
    title = re.search(r"<title>(.*?)</title>", b, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", b, re.S | re.I)
    meta = re.search(r'<meta[^>]*name=["\']description["\'][^>]*content=["\'](.*?)["\'][^>]*>', b, re.S | re.I)
    print("====", slug, "len", len(b))
    print("TITLE:", (title.group(1).strip() if title else None))
    print("H1:", (re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h1.group(1))).strip() if h1 else None))
    print("META:", (meta.group(1)[:120] if meta else None))
    # body text sample
    body = re.search(r"<body[^>]*>(.*)</body>", b, re.S | re.I)
    txt = re.sub(r"<script.*?</script>", " ", body.group(1), flags=re.S | re.I) if body else ""
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    print("TEXT:", txt[:300])
    print()