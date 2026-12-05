#!/usr/bin/env python3
import urllib.request, re, os, hashlib

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path, timeout=20):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", "replace")

# 1. style.css body
st, hd, body = get("/style.css")
print("STYLE.CSS:", st, hd.get("content-type"), "len", len(body))
print(body[:300].replace("\n", " "))
print("has <html:", "<html" in body[:1000].lower())

# 2. homepage internal links
st, hd, home = get("/")
links = re.findall(r'href="([^"]+)"', home)
print("\nHOMEPAGE links:", len(links))
internal = [l for l in links if l.startswith("page") or l in ("index.html", "about.html", "glossary.html", "search.html")]
print("internal-ish:", len(internal))
print(internal[:30])
print("has canonical:", re.findall(r'<link rel="canonical"[^>]*>', home))
print("meta robots:", re.findall(r'<meta name="robots"[^>]*>', home))

# 3. compare live vs local for a few
for f in ["page01-afford.html", "page03-leaky-faucet.html", "page04-hvac-filter.html"]:
    lp = os.path.join(".", f)
    if not os.path.exists(lp):
        print(f, "missing local"); continue
    local = open(lp, encoding="utf-8", errors="replace").read()
    # try extensionless live
    slug = f[:-5]
    st2, hd2, live = get("/" + slug)
    same = hashlib.md5(local.encode()).hexdigest() == hashlib.md5(live.encode()).hexdigest()
    print(f"\n{f}: local {len(local)} bytes, live {len(live)} bytes, identical={same}, live status={st2}")
    print("  local title:", re.search(r"<title>(.*?)</title>", local, re.S).group(1)[:80] if re.search(r"<title>(.*?)</title>", local, re.S) else None)
    print("  live  title:", re.search(r"<title>(.*?)</title>", live, re.S).group(1)[:80] if re.search(r"<title>(.*?)</title>", live, re.S) else None)
    ld_l = len(re.findall(r"application/ld\+json", local))
    ld_v = len(re.findall(r"application/ld\+json", live))
    print("  local ld blocks:", ld_l, "live ld blocks:", ld_v)

# 4. robots/sitemap files content
print("\n=== robots.txt local (first 400) ===")
print(open("robots.txt", encoding="utf-8", errors="replace").read()[:400])
print("=== sitemap.xml local (first 300) ===")
print(open("sitemap.xml", encoding="utf-8", errors="replace").read()[:300])
