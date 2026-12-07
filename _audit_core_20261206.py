import os, re, json, urllib.request, hashlib

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except Exception as e:
        return 0, str(e).encode()

def sig(data):
    return hashlib.md5(re.sub(rb"\s+", b" ", data)).hexdigest()[:12]

st, home = get("/")
hsig = sig(home)
print("home sig", hsig, "len", len(home))

for p in ["/about.html", "/glossary.html", "/search.html", "/browse.html", "/privacy.html", "/sitemap.xml", "/robots.txt", "/index.html", "/"]:
    st, data = get(p)
    text = data[:4000].decode("utf-8", "replace")
    t = re.search(r"<title>(.*?)</title>", text, re.S)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S | re.I)
    h1 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h1.group(1))).strip()[:70] if h1 else None
    print(f"{p:20} {st} len={len(data):6} sig={sig(data)} same_as_home={sig(data)==hsig} title={(t.group(1).strip()[:70] if t else None)!r} h1={h1!r}")

print("\ncontent dir:")
cd = "content"
if os.path.isdir(cd):
    files = sorted(f for f in os.listdir(cd) if f.endswith(".html"))
    print("count", len(files))
    print("core:", [f for f in files if f in ("about.html","glossary.html","search.html","browse.html","privacy.html","index.html")])
    print("non-page:", [f for f in files if not re.match(r"^page\d+", f)][:40])
else:
    print("no content dir")