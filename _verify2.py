import csv, json, re, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return r.status, r.headers.get("Content-Type", ""), r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", "ERR"), "", str(e)

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r for r in rows if r["fallback"] != "True"]

print("== title > 60 ==")
for r in real:
    if int(r["title_len"]) > 60:
        print(r["path"], r["title_len"], r["title"])

print("\n== live vs local search-index ==")
live = json.loads(get("https://5cd66aa1.knox-demand.pages.dev/search-index.json")[2])["pages"]
local = json.load(open("search-index.json"))["pages"]
ls = {p["slug"] for p in live}
print("live", len(ls), "local", len({p['slug'] for p in local}), "same set:", ls == {p['slug'] for p in local})
mismatch = []
for p in live:
    lr = next((x for x in local if x["slug"] == p["slug"]), None)
    if lr and p.get("title") != lr.get("title"):
        mismatch.append((p["slug"], p.get("title"), lr.get("title")))
print("title mismatches index vs local:", len(mismatch), mismatch[:5])

print("\n== sitemap / robots ==")
for path in ["sitemap.xml", "sitemap_index.xml", "robots.txt", "search-index.json"]:
    st, ct, body = get(f"https://5cd66aa1.knox-demand.pages.dev/{path}")
    print(f"{path:20} {st} {ct[:40]:40} bytes={len(body)} xml={body.lstrip()[:1]!r}")

print("\n== homepage links to about/glossary/sitemap ==")
_, _, home = get("https://5cd66aa1.knox-demand.pages.dev/")
for pat in [r'href=["\']([^"\']*(?:about|glossary|sitemap)[^"\']*)["\']']:
    print(sorted(set(re.findall(pat, home, re.I)))[:20])

print("\n== sample page01 local vs live ==")
loc = open("page01-afford.html", encoding="utf-8", errors="ignore").read()
print("local meta desc:", re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', loc)[:1])
print("local title:", re.findall(r"<title>(.*?)</title>", loc, re.S)[:1])
st, _, livebody = get("https://5cd66aa1.knox-demand.pages.dev/page01-afford.html")
print("live meta desc:", re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', livebody)[:1])
print("live title:", re.findall(r"<title>(.*?)</title>", livebody, re.S)[:1])
print("live h1:", re.findall(r"<h1[^>]*>(.*?)</h1>", livebody, re.S)[:1])
print("live jsonld count:", len(re.findall(r"application/ld\+json", livebody)))