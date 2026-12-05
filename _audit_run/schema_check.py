import urllib.request, urllib.error, re, json

def get(u, timeout=25):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), ""
    except Exception as e:
        return -1, str(e), ""

print("=== a2d8cfc8 ===")
for p in ["/", "/page01-afford.html", "/sitemap.xml", "/robots.txt"]:
    st, ct, b = get(f"https://a2d8cfc8.knox-demand.pages.dev{p}")
    print(f"  {p}: {st} {ct} {len(b)}B")

st, ct, html = get("https://a2d8cfc8.knox-demand.pages.dev/page01-afford.html")
if st == 200:
    t = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    print("  page01 title:", (t.group(1).strip()[:70] if t else "NONE"))

print("\n=== JSON-LD Article fields (page04) ===")
st, ct, html = get("https://5cd66aa1.knox-demand.pages.dev/page04-hvac-filter.html")
for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
    try:
        o = json.loads(m.group(1))
    except Exception as e:
        print("  parse error:", e); continue
    if isinstance(o, dict):
        print("  @type:", o.get("@type"))
        print("  keys:", sorted(o.keys()))
        print("  headline:", str(o.get("headline"))[:80])
        print("  has image:", bool(o.get("image")))
        print("  has author:", bool(o.get("author")))
        print("  has datePublished:", bool(o.get("datePublished")))
    else:
        print("  list of", len(o))

print("\n=== FAQPage sample ===")
for slug in ["page19-bed-bug-bites.html", "page20-toddler-bed.html"]:
    st, ct, html = get(f"https://5cd66aa1.knox-demand.pages.dev/{slug}")
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            o = json.loads(m.group(1))
        except Exception:
            continue
        if isinstance(o, dict) and o.get("@type") == "FAQPage":
            qs = o.get("mainEntity", [])
            print(f"  {slug}: {len(qs)} Q&A, sample Q:", str(qs[0].get("name"))[:70] if qs else "none")