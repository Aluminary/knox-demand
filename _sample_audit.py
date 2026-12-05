import urllib.request, re, sys, json

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def clean(s):
    if not s: return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&quot;", '"').replace("&#39;", "'")
    return re.sub(r"\s+", " ", s).strip()

def audit(path):
    url = BASE + path
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 SEO-Audit/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            status = r.getcode()
            final = r.geturl()
            html = r.read(600000).decode("utf-8", "replace")
    except Exception as e:
        return {"path": path, "error": str(e)[:200]}
    t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\'][^>]*>', html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    ld = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
    ok_ld, bad_ld = 0, []
    for i, block in enumerate(ld):
        try:
            json.loads(block)
            ok_ld += 1
        except Exception as e:
            bad_ld.append(i)
    return {
        "path": path,
        "status": status,
        "final": final.replace(BASE, ""),
        "title": clean(t.group(1)) if t else None,
        "meta": clean(m.group(1)) if m else None,
        "h1": clean(h1.group(1)) if h1 else None,
        "ld_count": len(ld),
        "ld_ok": ok_ld,
        "ld_bad": bad_ld,
        "bytes": len(html),
    }

if __name__ == "__main__":
    paths = sys.argv[1:] or ["/", "/page08-electrical", "/page100_exterior-exterior-repair-cost", "/page99_repair-service-repair-services", "/about.html", "/glossary.html", "/search"]
    for p in paths:
        print(json.dumps(audit(p), ensure_ascii=False))
