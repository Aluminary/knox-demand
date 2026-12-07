import re, json, sys, html, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

def fetch(slug):
    url = BASE + "/" + slug.lstrip("/")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.read(300000).decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return 0, ""

def parse(slug):
    st, h = fetch(slug)
    if not h:
        return slug, st, "", "", "0", "", "NO-BODY", "", ""
    t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    title = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t.group(1)))).strip() if t else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I)
    desc = ""
    if m:
        cm = re.search(r'content=["\'](.*?)["\']', m.group(0), re.S | re.I)
        if cm: desc = re.sub(r"\s+", " ", html.unescape(cm.group(1))).strip()
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    ld = re.findall(r'<script[^>]*type=["\']?application/ld\+json["\']?[^>]*>(.*?)</script>', h, re.S | re.I)
    types = []
    for b in ld:
        try:
            o = json.loads(b.strip())
            for x in (o if isinstance(o, list) else [o]):
                if isinstance(x, dict) and x.get("@type"):
                    types.append(str(x["@type"]))
        except Exception:
            types.append("INVALID_JSON")
    return slug, st, title, f"{len(h1)}x", desc, " | ".join(types), ""

if __name__ == "__main__":
    slugs = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    with ThreadPoolExecutor(max_workers=8) as ex:
        rows = list(ex.map(parse, slugs))
    for slug, st, title, h1n, desc, ld, _ in rows:
        print(f"{slug}\t{st}\tH1={h1n}\t{len(title)}\t{len(desc)}\tLD={ld}\t{title[:60]}\t{desc[:40]}")
    print("TOTAL", len(rows), "non200", sum(1 for r in rows if r[1] != 200))
