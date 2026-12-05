import os, re, json, urllib.request, concurrent.futures, csv
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title=False; self.title=[]; self.h1=[]; self._h1=None
        self.ld=[]; self._ld=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="title": self.in_title=True
        elif tag=="h1": self._h1=[]
        elif tag=="script" and (a.get("type") or "").lower()=="application/ld+json": self._ld=[]
    def handle_endtag(self, tag):
        if tag=="title": self.in_title=False
        elif tag=="h1": self.h1.append("".join(self._h1 or [])); self._h1=None
        elif tag=="script" and self._ld is not None: self.ld.append("".join(self._ld)); self._ld=None
    def handle_data(self, d):
        if self.in_title: self.title.append(d)
        if self._h1 is not None: self._h1.append(d)
        if self._ld is not None: self._ld.append(d)

def fetch(slug):
    try:
        req=urllib.request.Request(BASE+"/"+slug, headers={"User-Agent":UA})
        with urllib.request.urlopen(req, timeout=25) as r:
            return slug, r.status, r.read().decode("utf-8","replace")
    except urllib.error.HTTPError as e:
        return slug, e.code, ""
    except Exception as e:
        return slug, None, ""

def parse(html):
    p=P(); p.feed(html)
    title="".join(p.title).strip()
    h1=re.sub(r"\s+"," ","".join(p.h1)).strip() if p.h1 else ""
    ld_ok=0; ld_bad=0; urlbug=0; types=[]
    for b in p.ld:
        if "https://https://" in b or ".knox-demand.pages.dev.knox-demand.pages.dev" in b:
            urlbug += 1
        try:
            j=json.loads(b); ld_ok+=1
            if isinstance(j,dict): types.append(j.get("@type"))
            elif isinstance(j,list):
                for x in j:
                    if isinstance(x,dict): types.append(x.get("@type"))
        except Exception: ld_bad+=1
    return title, len(p.h1), h1, len(p.ld), ld_ok, ld_bad, urlbug, types

# --- audit all extras (local html not in index) ---
req=urllib.request.Request(BASE+"/search-index.json", headers={"User-Agent":UA})
idx=set(p["slug"] for p in json.load(urllib.request.urlopen(req, timeout=60)).get("pages",[]))
local=[f for f in os.listdir(".") if f.endswith(".html")]
extras=[s for s in local if s not in idx]
print("extras:", len(extras))
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    for slug,status,html in ex.map(fetch, extras):
        if not html:
            rows.append(dict(slug=slug,status=status,title="",h1=0,h1t="",meta=0,ld=0,ldbad=0,urlbug=0,types=[]))
            continue
        t,hc,ht,n,ok,bad,ub,types=parse(html)
        rows.append(dict(slug=slug,status=status,title=t,h1=hc,h1t=ht,meta=0,ld=n,ldbad=bad,urlbug=ub,types=types))

print("extras status:", {s: sum(1 for r in rows if r["status"]==s) for s in sorted({r["status"] for r in rows}, key=str)})
print("extras title missing:", sum(1 for r in rows if not r["title"]))
print("extras h1!=1:", [(r["slug"],r["h1"]) for r in rows if r["h1"]!=1][:10])
print("extras ld bad:", sum(r["ldbad"] for r in rows), "urlbug pages:", sum(1 for r in rows if r["urlbug"]))
print("extras with Article:", sum(1 for r in rows if "Article" in r["types"]))
print("extras with FAQPage:", sum(1 for r in rows if "FAQPage" in r["types"]))

# compare titles of extras to indexed titles for duplicates
import csv
idxrows={r["slug"]:r for r in csv.DictReader(open("_cron_audit.csv", encoding="utf-8"))}
idx_titles={r["title"].strip().lower() for r in idxrows.values()}
dups=[r for r in rows if r["title"].strip().lower() in idx_titles]
print("extras with duplicate title of indexed page:", len(dups))
print("sample dup titles:", [(r["slug"], r["title"][:70]) for r in dups[:10]])

with open("_cron_extras.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)