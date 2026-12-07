import re, requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

def get(p):
    r = requests.get(BASE + p, headers=UA, timeout=30)
    return r.status_code, r.headers.get("content-type"), r.text

st, ct, h = get("/")
print("HOME", st, ct, "len", len(h))
print("--- head ---")
print(h[:3000])
print("\n--- all hrefs (first 40) ---")
links = re.findall(r'href="([^"]+)"', h, re.I)
print(len(links), links[:40])
print("\n--- canonical/og tags ---")
for pat in [r'<link[^>]*canonical[^>]*>', r'<meta[^>]*og:title[^>]*>', r'<meta[^>]*og:image[^>]*>']:
    print(re.findall(pat, h, re.I)[:3])

print("\n--- article head ---")
st, ct, h2 = get("/page01-afford")
print(st, ct, len(h2))
print(h2[:2500])
print("\ncanonical match:", re.findall(r'<link[^>]*canonical[^>]*>', h2, re.I))
print("\n--- article tail links sample ---")
print(re.findall(r'href="([^"]+)"', h2, re.I)[:30])