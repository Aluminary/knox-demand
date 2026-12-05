import re, json, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
req = urllib.request.Request(BASE + "/search", headers={"User-Agent": UA})
h = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
title = re.search(r"<title>(.*?)</title>", h, re.S | re.I).group(1).strip()
desc = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S | re.I)
print("title:", title)
print("desc:", desc.group(1) if desc else None, "len", len(desc.group(1)) if desc else 0)
h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
print("h1 count:", len(h1s))
for x in h1s:
    print(" h1:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x)).strip())
print("malformed:", "https://https://" in h)
for m in re.finditer(r'https://https://', h):
    print(" ctx:", h[max(0, m.start()-100):m.start()+150].replace("\n", " "))
    break
print("jsonld blocks:", len(re.findall(r'application/ld\+json', h)))
print("SearchPage:", '"SearchPage"' in h)
print("len:", len(h))