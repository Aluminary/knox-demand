import urllib.request, re, html as h

URL = "https://5cd66aa1.knox-demand.pages.dev"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.status, r.read()

slug = "page03-leaky-faucet.html"
path = slug[:-5]
url = URL + "/" + path
try:
    st, body = fetch(url)
    text = body.decode("utf-8", errors="replace")
    print("HTTP:", st, "len:", len(text))
    # Check h1
    pattern = re.compile(r'<h1[^>]*>(.*?)</h1>', re.S | re.I)
    print("Number of h1 tags:", len(pattern.findall(text)))
    m = pattern.finditer(text)
    for i, mm in enumerate(m):
        inner = mm.group(1)
        txt = re.sub(r'<[^>]+>', ' ', inner)
        txt = h.unescape(txt).strip()
        txt = re.sub(r'\s+', ' ', txt)
        print(f"h1 #{i}: repr={repr(txt[:80])}")
    # Check schema
    print("Has schema:", bool(re.search(r'<script[^>]+application/ld\+json', text, re.I)))
    # Check meta description
    m2 = re.search(r'<meta name="description" content="(.*?)"', text)
    print("Meta description:", m2.group(1) if m2 else None)
    # Check canonical
    m3 = re.findall(r'<link[^>]*rel=["\']canonical["\'][^>]*>', text, re.I)
    print("Canonical:", len(m3))
except Exception as e:
    import traceback
    traceback.print_exc()
