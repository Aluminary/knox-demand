import re, urllib.request
BASE = "https://5cd66aa1.knox-demand.pages.dev"
for slug in ["page23_hvac-furnace-repair.html", "page100_home-repair-home-repairs.html"]:
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0 audit"})
    b = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    print("====", slug, "len", len(b))
    print("title:", re.search(r"<title>(.*?)</title>", b, re.S | re.I).group(1).strip())
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", b, re.S | re.I)
    print("h1:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h1.group(1))).strip() if h1 else None)
    body = re.search(r"<body[^>]*>(.*)</body>", b, re.S | re.I).group(1)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", body)
    txt = re.sub(r"\s+", " ", txt).strip()
    print("text chars:", len(txt), "words:", len(txt.split()))
    print(txt[:500])