#!/usr/bin/env python3
import urllib.request, urllib.parse, re, json, sys

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def fetch(path, timeout=20):
    url = BASE + path
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEOBot/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read().decode("utf-8", "replace")
            return r.status, r.geturl(), dict(r.headers), body
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "replace")
        except Exception:
            body = ""
        return e.code, url, dict(e.headers), body

def analyze(body):
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else None
    m = re.search(r'<meta\s+name=["\']description["\'][^>]*content=["\'](.*?)["\']', body, re.S | re.I)
    desc = m.group(1).strip() if m else None
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    h1 = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip() for x in h1]
    ld = re.findall(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', body, re.S | re.I)
    types = []
    for s in ld:
        try:
            d = json.loads(s.strip())
            if isinstance(d, dict):
                types.append(d.get("@type"))
            elif isinstance(d, list):
                types.extend([x.get("@type") for x in d if isinstance(x, dict)])
        except Exception as e:
            types.append("PARSE_ERROR:" + str(e)[:50])
    return title, desc, h1, types, len(ld)

if __name__ == "__main__":
    for p in sys.argv[1:] or ["/", "/page01-afford", "/page01-afford.html", "/content/page01-afford.html", "/sitemap.xml", "/robots.txt"]:
        st, fin, hdrs, body = fetch(p)
        print("=" * 70)
        print(p, "->", st, fin[:120], "ctype:", hdrs.get("Content-Type"), "robots:", hdrs.get("x-robots-tag"))
        print("bytes:", len(body))
        if "<html" in body[:1000].lower():
            title, desc, h1, types, nld = analyze(body)
            print("title:", title)
            print("desc len:", len(desc) if desc else None, "| desc:", (desc or "")[:100])
            print("h1:", h1[:2])
            print("jsonld:", nld, types[:6])
        else:
            print(body[:300])
