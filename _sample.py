import json, os, re, urllib.request, concurrent.futures as cf

base = "https://5cd66aa1.knox-demand.pages.dev"
files = [f for f in os.listdir(".") if f.endswith(".html")]
real = [f for f in files if f.startswith("page") or f in ("index.html", "about.html", "glossary.html", "home.html")]
print("real page files:", len(real))

def fetch(slug):
    url = base + "/" + slug
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        html = r.read().decode("utf-8", "ignore")
        return slug, r.status, html
    except Exception as e:
        return slug, getattr(e, "code", "ERR"), str(e)

def title(html):
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

missing = [f for f in real if not f.startswith("page0") and not f.startswith("page1") and not f.startswith("page2")]
test = ["page100_exterior-exterior-repair-cost.html", "page142_appliances-appliance-repair-checklist.html", "page300_test.html", "index.html", "about.html", "glossary.html"]
with cf.ThreadPoolExecutor(12) as ex:
    for slug, code, html in ex.map(fetch, test):
        if isinstance(html, str) and len(html) > 2000:
            print(f"{slug:55} {code} title={title(html)[:80]!r}")
        else:
            print(f"{slug:55} {code} {str(html)[:100]}")