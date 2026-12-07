import hashlib, os, re
from urllib.request import Request, urlopen

base = r"C:\Users\Nathans first comput\knox\content"
def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]

def fetch(host, path):
    url = f"https://{host}{path}"
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(req, timeout=20) as r:
            body = r.read()
            return r.getcode(), len(body), hashlib.sha256(body).hexdigest()[:16], body
    except Exception as e:
        return 0, 0, "", str(e).encode()

hosts = ["5cd66aa1", "a2d8cfc8", "e70725fe"]
pages = ["/", "/index.html", "/about.html", "/page21-mattress.html", "/page20-toddler-bed.html"]
for host in hosts:
    print(f"\n=== {host} ===")
    for p in pages:
        code, n, h, body = fetch(host, p)
        local = p.lstrip("/")
        if local in ("index.html", ""):
            local = "index.html"
        lh = sha_file(os.path.join(base, local)) if os.path.exists(os.path.join(base, local)) else "MISSING"
        title = ""
        if body:
            m = re.search(rb"<title[^>]*>(.*?)</title>", body, re.S | re.I)
            title = re.sub(rb"\s+", b" ", m.group(1)).decode("utf-8", "replace")[:70] if m else ""
        print(f"{p:<28} {code} bytes={n:<6} sha={h} local_sha={lh} match={h==lh} title={title!r}")

print("\n=== live sitemap/robots ===")
for p in ["/sitemap.xml", "/robots.txt", "/feed.xml", "/site.webmanifest"]:
    code, n, h, body = fetch("5cd66aa1", p)
    print(f"{p:<22} {code} bytes={n} ctype={body[:40]!r}")
