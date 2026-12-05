import csv, json, os, re, urllib.request, urllib.error
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False; self.title = []; self.h1 = []; self._h1 = None
        self.ld = []; self._ld = None; self.desc = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_title = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description": self.desc = a.get("content")
        elif tag == "h1": self._h1 = []
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json": self._ld = []
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        elif tag == "h1": self.h1.append("".join(self._h1 or [])); self._h1 = None
        elif tag == "script" and self._ld is not None: self.ld.append("".join(self._ld)); self._ld = None
    def handle_data(self, d):
        if self.in_title: self.title.append(d)
        if self._h1 is not None: self._h1.append(d)
        if self._ld is not None: self._ld.append(d)


def info(slug):
    st, html = fetch(BASE + "/" + slug)
    p = P(); p.feed(html)
    title = re.sub(r"\s+", " ", "".join(p.title)).strip()
    h1 = re.sub(r"\s+", " ", "".join(p.h1)).strip() if p.h1 else ""
    types = []
    for b in p.ld:
        try:
            j = json.loads(b)
            for n in (j if isinstance(j, list) else [j]):
                if isinstance(n, dict):
                    if n.get("@graph"):
                        types += [g.get("@type") for g in n["@graph"] if isinstance(g, dict)]
                    else:
                        types.append(n.get("@type"))
        except Exception:
            types.append("BADJSON")
    return st, title, h1, p.desc, types, len(p.ld)


print("=== 15 pages missing meta ===")
for r in rows:
    if not r["meta"]:
        print(r["slug"], "|", r["title"][:60], "| types:", r["types"])

print("\n=== 17 pages with malformed https://https:// in JSON-LD ===")
bad = []
for r in rows:
    st, html = fetch(BASE + "/" + r["slug"])
    if "https://https://" in html:
        bad.append(r["slug"])
print(len(bad))
for s in bad:
    print(" ", s)

print("\n=== unindexed local HTML files ===")
for slug in [".audit_scratch/home.html", ".audit_scratch/page01.html", "about.html", "dummy_check.html",
             "glossary.html", "live_home.html", "live_p01.html", "live_p03.html", "live_p19.html",
             "live_page01.html", "page08-electrical.html",
             "page500-story-home-journey.html.html", "page501-story-home-fixes-planting.html.html", "search.html"]:
    st, title, h1, desc, types, nld = info(slug)
    print(f"{slug} | {st} | title={title[:70]!r} | h1={h1[:50]!r} | meta={bool(desc)} | ld={nld} {types}")

print("\n=== robots.txt / sitemap.xml ===")
for path in ["robots.txt", "sitemap.xml", "sitemap_index.xml"]:
    st, body = fetch(BASE + "/" + path)
    print(path, st, "len", len(body), "|", body[:200].replace("\n", " ")[:200])

print("\n=== sample FAQPage JSON-LD (page06) ===")
st, html = fetch(BASE + "/page06-electrical.html")
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
print(m.group(1)[:2500] if m else "none")
print("\n=== sample Article JSON-LD (page20 or later) ===")
for slug in ["page20-", "page30-"]:
    pass
st, html = fetch(BASE + "/page18-plumbing.html")
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
print(m.group(1)[:2000] if m else "none")