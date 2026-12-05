import urllib.request, re
BASE = "https://5cd66aa1.knox-demand.pages.dev"
for slug in ["index.html", "page01-afford.html", "page100_appliances-appliance-repairs-near-me.html"]:
    try:
        req = urllib.request.Request(f"{BASE}/{slug}", headers={"User-Agent": "Mozilla/5.0"})
        r = urllib.request.urlopen(req, timeout=30)
        html = r.read().decode("utf-8", "replace")
        print("="*20, slug, r.status, len(html))
        print("TITLE:", re.search(r"<title>(.*?)</title>", html, re.S|re.I).group(1)[:120])
        h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S|re.I)
        print("H1s:", len(h1), [re.sub("<[^>]+>", "", x)[:100] for x in h1])
        md = re.search(r'<meta name="description" content="(.*?)"', html, re.S|re.I)
        print("META:", (md.group(1)[:160] if md else None))
        ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S|re.I)
        print("LD blocks:", len(ld))
        for b in ld[:2]:
            try:
                import json
                j = json.loads(b)
                print("  type:", j.get("@type") if isinstance(j, dict) else type(j))
            except Exception as e:
                print("  bad json:", e, b[:80])
    except Exception as e:
        print("="*20, slug, "ERROR", e)