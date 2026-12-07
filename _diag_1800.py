import re, json, requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36"}
BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path):
    try:
        r = requests.get(BASE + path, timeout=30, headers=UA)
        return r.status_code, r.text
    except Exception as e:
        return "ERR", str(e)

for p in ["/", "/about", "/browse", "/glossary", "/privacy", "/search", "/dummy_check", "/live_home", "/page01-afford", "/page19-bed-bug-bites"]:
    st, html = get(p)
    t = re.search(r"<title>(.*?)</title>", html, re.S)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    meta = re.search(r'<meta name="description" content="(.*?)"', html, re.S)
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    print("=" * 100)
    print(p, "HTTP", st, "len", len(html))
    print("TITLE:", (t.group(1).strip() if t else None))
    print("META:", (meta.group(1)[:120] if meta else None))
    print("H1:", [re.sub(r"\s+", " ", re.sub("<[^>]+>", "", h)).strip()[:90] for h in h1])
    print("LD blocks:", len(ld))
    for i, b in enumerate(ld[:3]):
        s = b.strip()
        print(f"  LD{i} head: {s[:200]}")
        if "https://https://" in s or "pages.dev.knox-demand.pages.dev" in s:
            idx = s.find("pages.dev.knox-demand.pages.dev")
            print("  MALFORMED AROUND:", s[max(0, idx-120):idx+160])