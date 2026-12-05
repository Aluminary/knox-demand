import os, re, json, urllib.request, urllib.parse, concurrent.futures, csv, time
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": UA})
d = json.load(urllib.request.urlopen(req, timeout=60))
pages = d.get("pages", [])
slugs = [p.get("slug") for p in pages]

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False; self.title = []
        self.in_desc = False; self.desc = None
        self.h1 = []; self._h1 = None
        self.ld = []; self._ld = None
        self.canonical = None
        self.lang = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_title = True
        elif tag == "meta" and a.get("name","").lower() == "description":
            self.desc = a.get("content")
        elif tag == "meta" and a.get("property","").lower() == "og:title":
            pass
        elif tag == "h1":
            self._h1 = []
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._ld = []
        elif tag == "link" and a.get("rel","").lower() == "canonical":
            self.canonical = a.get("href")
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        elif tag == "h1": self.h1.append("".join(self._h1 or [])); self._h1 = None
        elif tag == "script" and self._ld is not None:
            self.ld.append("".join(self._ld)); self._ld = None
    def handle_data(self, data):
        if self.in_title: self.title.append(data)
        if self._h1 is not None: self._h1.append(data)
        if self._ld is not None: self._ld.append(data)

def fetch(slug):
    url = BASE + "/" + slug
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=25) as r:
            final = r.geturl()
            html = r.read().decode("utf-8", "replace")
            return slug, r.status, final, html, None
    except urllib.error.HTTPError as e:
        try: body = e.read().decode("utf-8", "replace")
        except Exception: body = ""
        return slug, e.code, url, body, f"HTTP {e.code}"
    except Exception as e:
        return slug, None, url, "", repr(e)

def parse(html):
    p = P(); p.feed(html)
    title = "".join(p.title).strip()
    h1s = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip() for h in p.h1]
    types = []; bad = 0
    for b in p.ld:
        try:
            j = json.loads(b)
            if isinstance(j, dict): types.append(j.get("@type"))
            elif isinstance(j, list):
                for x in j:
                    if isinstance(x, dict): types.append(x.get("@type"))
        except Exception:
            bad += 1
    return title, h1s, p.desc, len(p.ld), bad, types, p.canonical

results = []
t0 = time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    for i, (slug, status, final, html, err) in enumerate(ex.map(fetch, slugs)):
        if html is None:
            results.append(dict(slug=slug, status=status, final=final, title="", h1_count=0, h1="", meta=None, meta_len=0, ld=0, ld_bad=0, types=[], canonical=None, err=err or ""))
            continue
        title, h1s, meta, ld, ld_bad, types, canonical = parse(html)
        results.append(dict(slug=slug, status=status, final=final, title=title, h1_count=len(h1s),
            h1=h1s[0] if h1s else "", meta=meta, meta_len=len(meta) if meta else 0,
            ld=ld, ld_bad=ld_bad, types=types, canonical=canonical, err=err))

with open("_cron_audit.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
    w.writeheader(); w.writerows(results)

print("audited:", len(results), "in", round(time.time()-t0,1), "s")
print("status:", {s: sum(1 for r in results if r["status"]==s) for s in sorted({r["status"] for r in results}, key=lambda x: str(x))})
print("title missing:", sum(1 for r in results if not r["title"]))
print("h1 count dist:", {n: sum(1 for r in results if r["h1_count"]==n) for n in sorted({r["h1_count"] for r in results})})
print("meta missing:", sum(1 for r in results if not r["meta"]))
print("meta len dist:", min([r["meta_len"] for r in results if r["meta_len"]], default=0), max([r["meta_len"] for r in results if r["meta_len"]], default=0))
print("ld blocks dist:", {n: sum(1 for r in results if r["ld"]==n) for n in sorted({r["ld"] for r in results})})
print("ld invalid:", sum(1 for r in results if r["ld_bad"]))
print("double https url:", sum(1 for r in results if "https://https://" in (r["final"] or "") + (r["canonical"] or "")))
print("canonical missing:", sum(1 for r in results if not r["canonical"]))