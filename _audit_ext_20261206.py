import urllib.request, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.geturl(), r.read(), dict(r.headers)
    except Exception as e:
        return 0, "", str(e).encode(), {}

def info(path):
    st, final, data, h = get(path)
    text = data.decode("utf-8", "replace")
    t = re.search(r"<title>(.*?)</title>", text, re.S)
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', text, re.I | re.S)
    print(f"{path:<34} {st} len={len(data):6} final={final.split('/')[-1][:40]:<40} meta={bool(m)} title={(t.group(1).strip()[:60] if t else None)!r} bad={text.count('https://https://')}")
    return st, len(data), bool(m)

print("page01 variants:")
for p in ["/page01-afford.html", "/page01-afford", "/page01-afford.html?cb=1", "/page01-afford?cb=1"]:
    info(p)

print("\npage06 variants:")
for p in ["/page06-electrical.html", "/page06-electrical", "/page06-electrical.html?cb=1", "/page06-electrical?cb=1"]:
    info(p)

print("\npage02 variants:")
for p in ["/page02-preapproval.html", "/page02-preapproval"]:
    info(p)