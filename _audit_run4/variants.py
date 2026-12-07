import urllib.request, re, os

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.headers.get("content-type"), r.read()
    except Exception as e:
        return "ERR", "", str(e).encode()

print("=== URL variants ===")
for p in ["/about", "/privacy", "/glossary", "/browse", "/page08-electrical", "/sitemap", "/robots"]:
    st, ct, b = get(p)
    title = ""
    if isinstance(b, bytes):
        m = re.search(r"<title>(.*?)</title>", b[:3000].decode("utf-8", "replace"), re.S | re.I)
        title = m.group(1).strip() if m else ""
    print(f'{p:<30} {st} {ct} {len(b) if isinstance(b, bytes) else b} {title[:70]}')

print()
print("=== local meta check ===")
for f in ["page01-afford.html", "page02-preapproval.html", "page03-leaky-faucet.html",
          "page04-hvac-filter.html", "page05-unclog-sink.html"]:
    raw = open(os.path.join("content", f), encoding="utf-8", errors="replace").read()
    md = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', raw, re.I | re.S)
    m = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    print(f"{f:<32} title={len(m.group(1).strip()) if m else 0:>3} meta_len={len(md.group(1)) if md else 0:>3} bytes={len(raw)}")