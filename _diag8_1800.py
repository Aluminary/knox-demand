import re, requests, json

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

def get(p):
    return requests.get(BASE + p, headers=UA, timeout=30).text

for p in ["/page22", "/page30", "/page100_appliances-appliance-repairs-near-me", "/page01-afford"]:
    h = get(p)
    print("=" * 90)
    print(p, "len", len(h))
    ld = re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)
    print("LD blocks:", len(ld))
    for b in ld[:2]:
        print("  ", b.strip()[:500].replace("\n", " "))
    print("canonical:", re.findall(r'<link[^>]*canonical[^>]*>', h, re.I))
    print("og:image:", bool(re.search(r'og:image', h, re.I)))
    print("anchors:", len(re.findall(r"<a\s+href", h, re.I)))
    print("internal hrefs:", re.findall(r'href="([^"]*(?:\.html|/page|/about|/glossary|/search)[^"]*)"', h, re.I)[:12])
    print("text sample:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", h)))[:300])