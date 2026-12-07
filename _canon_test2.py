import re, urllib.request

base = "https://5cd66aa1.knox-demand.pages.dev/"
for slug in ["page01-afford.html", "page99_repair-service-repair-services.html", "page100_appliances-appliance-repairs-near-me.html", "page153_DIY-diy.html", "page238_home-improvement-home-improvement-tips.html"]:
    try:
        html = urllib.request.urlopen(urllib.request.Request(base + slug, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read().decode("utf-8", "ignore")
    except Exception as e:
        print(slug, "ERR", e)
        continue
    title = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    meta = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I)
    canon = re.search(r'<link[^>]*canonical[^>]*>', html, re.I)
    h1 = len(re.findall(r"<h1", html, re.I))
    print(f"--- {slug} len={len(html)} h1={h1}")
    print("   title:", (title.group(1).strip()[:90] if title else None))
    print("   meta :", (meta.group(0)[:120] if meta else None))
    print("   canon:", (canon.group(0)[:160] if canon else None))
