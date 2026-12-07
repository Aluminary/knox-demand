import requests, re, json
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}

def show(path):
    r = requests.get(BASE + path, timeout=30, headers=UA)
    html = r.text
    print("=" * 100)
    print(path, r.status_code, "len", len(html))
    print("final url:", r.url, "redirected:", r.url != BASE + path)
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    print("title:", re.sub(r"\s+", " ", m.group(1)).strip() if m else "NONE")
    metas = re.findall(r"<meta[^>]+name=[\"']description[\"'][^>]*>", html, re.I)
    print("meta desc count:", len(metas))
    for x in metas[:2]:
        print("  ", x[:300])
    soup = BeautifulSoup(html, "html.parser")
    print("h1:", [re.sub(r"\s+", " ", h.get_text(" ", strip=True)) for h in soup.find_all("h1")])
    blocks = soup.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()})
    print("ld blocks:", len(blocks))
    for i, b in enumerate(blocks[:3]):
        raw = (b.string or b.get_text() or "").strip()
        print(f"  --block{i}-- len {len(raw)}")
        print(raw[:500])
        if "https://https://" in raw or "pages.dev.pages.dev" in raw:
            print("  *** MALFORMED HOST MATCH ***")
    # head meta sample
    head = str(soup.head)[:1500] if soup.head else html[:1500]
    print("HEAD SNIPPET:")
    print(head[:1200])

for p in ["/", "/about.html", "/browse.html", "/glossary.html", "/privacy.html", "/page01-afford.html", "/page19-bed-bug-bites.html", "/page20-toddler-bed.html", "/search.html"]:
    show(p)
