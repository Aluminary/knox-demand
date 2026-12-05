import urllib.request, re, json, os

BASE = "https://5cd66aa1.knox-demand.pages.dev"
paths = ["/", "/page01-afford", "/page07-toilet", "/page09-hvac-system", "/page100_appliances-appliance-repairs-near-me", "/page99_repair-service-repair-services", "/search", "/page08-electrical"]

def clean(s):
    if not s: return ""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()

for p in paths:
    print("\n" + "="*100)
    print(p)
    try:
        req = urllib.request.Request(BASE + p, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            html = r.read(600000).decode("utf-8", "replace")
            print("status", r.getcode(), "bytes", len(html), "final", r.geturl())
            print("x-robots:", r.headers.get("x-robots-tag"))
    except Exception as e:
        print("ERR", e); continue
    for name, pat in [
        ("title", r"<title[^>]*>(.*?)</title>"),
        ("meta desc", r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']'),
        ("robots", r'<meta[^>]+name=["\']robots["\'][^>]*content=["\'](.*?)["\']'),
        ("canonical", r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']'),
        ("og:url", r'<meta[^>]+property=["\']og:url["\'][^>]*content=["\'](.*?)["\']'),
    ]:
        m = re.search(pat, html, re.S | re.I)
        print(f"{name}: {clean(m.group(1))[:300] if m else 'MISSING'}")
    lds = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
    print("ld blocks:", len(lds))
    for i, b in enumerate(lds):
        try:
            obj = json.loads(b)
            print(f"  LD{i} type={obj.get('@type') if isinstance(obj,dict) else type(obj).__name__} keys={list(obj)[:12] if isinstance(obj,dict) else ''}")
            s = json.dumps(obj, ensure_ascii=False)
            for pat in [r"https://https://", r"01fc8521", r"49ac77ed", r"e70725fe", r"a2d8cfc8", r"5cd66aa1"]:
                if re.search(pat, s):
                    print(f"    contains {pat}: {re.findall(pat, s)[:3]}")
            print("    url fields:", re.findall(r'"(?:url|@id|mainEntityOfPage)"\s*:\s*"([^"]+)"', s)[:5])
        except Exception as e:
            print(f"  LD{i} INVALID: {e}")
