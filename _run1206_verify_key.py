import re, json, requests, hashlib
HDR = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36"}

def info(base, path):
    u = base + path
    try:
        r = requests.get(u, timeout=30, headers=HDR)
        h = r.text
        t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
        t = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
        m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S | re.I)
        meta = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
        h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
        ld = re.findall(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", h, re.S | re.I)
        bad = 0
        for b in ld:
            try:
                json.loads(b)
            except Exception:
                bad += 1
        can = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', h, re.I)
        print(f"{path:<42} {r.status_code} noindex={'noindex' in r.headers.get('X-Robots-Tag','').lower()} "
              f"meta={len(meta):<3} H1={len(h1)} LDbad={bad} can={can.group(1)[:70] if can else 'NONE'}")
        print(f"    title: {t[:110]}")
        if meta:
            print(f"    meta: {meta[:110]}")
        # soft 404 compare to homepage
        if path not in ("/",):
            hh = requests.get(base, timeout=30, headers=HDR).text
            print(f"    soft404: {hashlib.md5(re.sub(chr(92)+'s+',' ',h).encode()).hexdigest()[:8] == hashlib.md5(re.sub(chr(92)+'s+',' ',hh).encode()).hexdigest()[:8]}")
    except Exception as e:
        print(path, "ERR", e)

print("=== PREVIEW 5cd66aa1 ===")
for p in ["/", "/about", "/browse", "/glossary", "/page01-afford", "/page08-electrical",
          "/page500-story-home-journey", "/page501-story-home-fixes-planting", "/privacy", "/search"]:
    info("https://5cd66aa1.knox-demand.pages.dev", p)
print("\n=== PRODUCTION apex ===")
for p in ["/", "/page01-afford", "/page02-preapproval", "/page08-electrical", "/page12-pests",
          "/page500-story-home-journey", "/page501-story-home-fixes-planting", "/privacy", "/search"]:
    info("https://knox-demand.pages.dev", p)
