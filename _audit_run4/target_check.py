import urllib.request, json, re
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = []; self.in_t = False
        self.meta_desc = None
        self.h1 = []; self.in_h1 = False
        self.ld = []; self.in_ld = False; self.buf = []
        self.canon = None
    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title": self.in_t = True
        elif tag == "h1": self.in_h1 = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description" and self.meta_desc is None:
            self.meta_desc = a.get("content", "")
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical": self.canon = a.get("href", "")
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.in_ld = True; self.buf = []
    def handle_endtag(self, tag):
        if tag == "title": self.in_t = False
        elif tag == "h1": self.in_h1 = False
        elif tag == "script" and self.in_ld:
            self.in_ld = False
            if "".join(self.buf).strip(): self.ld.append("".join(self.buf).strip())
    def handle_data(self, d):
        if self.in_t: self.title.append(d)
        if self.in_h1: self.h1.append(d)
        if self.in_ld: self.buf.append(d)

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.status, r.headers.get("content-type"), r.read()

paths = ["/", "/about.html", "/browse.html", "/glossary.html", "/page08-electrical.html",
         "/page500-story-home-journey.html", "/page501-story-home-fixes-planting.html",
         "/privacy.html", "/search.html", "/sitemap.xml", "/robots.txt"]
for p in paths:
    try:
        st, ct, body = get(p)
        txt = body.decode("utf-8", "replace")
        par = P(); par.feed(txt)
        title = " ".join("".join(par.title).split())
        h1 = " ".join("".join(par.h1).split())
        types = []
        for raw in par.ld:
            try:
                o = json.loads(raw)
                if isinstance(o, dict):
                    t = o.get("@type")
                    types.append(t if isinstance(t, str) else str(t))
                elif isinstance(o, list):
                    for x in o:
                        if isinstance(x, dict):
                            t = x.get("@type"); types.append(t if isinstance(t, str) else str(t))
            except Exception:
                types.append("INVALID")
        print(f'{p:<45} http={st} ct={ct} bytes={len(body)}')
        print(f'    title={title[:90]!r}')
        print(f'    h1={h1[:90]!r} meta_len={len(par.meta_desc or "")} canonical={par.canon!r} ld_types={types[:6]}')
        print(f'    is_homepage_title={"Every Homeowner Question" in title}')
    except Exception as e:
        print(p, "ERR", type(e).__name__, e)