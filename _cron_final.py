import os, re, json, urllib.request, concurrent.futures, csv
from html.parser import HTMLParser

BASE="https://5cd66aa1.knox-demand.pages.dev"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title=False; self.title=[]; self.h1=[]; self._h1=None
        self.desc=None; self.ld=[]; self._ld=None; self.can=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="title": self.in_title=True
        elif tag=="meta" and (a.get("name") or "").lower()=="description": self.desc=a.get("content")
        elif tag=="h1": self._h1=[]
        elif tag=="link" and (a.get("rel") or "").lower()=="canonical": self.can=a.get("href")
        elif tag=="script" and (a.get("type") or "").lower()=="application/ld+json": self._ld=[]
    def handle_endtag(self, tag):
        if tag=="title": self.in_title=False
        elif tag=="h1": self.h1.append("".join(self._h1 or [])); self._h1=None
        elif tag=="script" and self._ld is not None: self.ld.append("".join(self._ld)); self._ld=None
    def handle_data(self, data):
        if self.in_title: self.title.append(data)
        if self._h1 is not None: self._h1.append(data)
        if self._ld is not None: self._ld.append(data)

def get(slug):
    try:
        r=urllib.request.urlopen(urllib.request.Request(BASE+"/"+slug, headers={"User-Agent":UA}), timeout=25)
        return slug, r.status, r.read().decode("utf-8","replace")
    except urllib.error.HTTPError as e:
        return slug, e.code, ""
    except Exception as e:
        return slug, None, ""

def analyze(slug, status, html):
    out=dict(slug=slug, status=status, title="", h1=0, h1text="", meta=None, meta_len=0, can=None,
             ld_blocks=0, ld_ok=0, ld_bad=0, types=[], urlbug=False, qa=0, article_fields=0)
    if not html: return out
    p=P(); p.feed(html)
    out["title"]="".join(p.title).strip()
    out["h1"]=len(p.h1)
    out["h1text"]=re.sub(r"\s+"," ","".join(p.h1)).strip() if p.h1 else ""
    out["meta"]=p.desc
    out["meta_len"]=len(p.desc) if p.desc else 0
    out["can"]=p.can
    for b in p.ld:
        out["ld_blocks"]+=1
        if "https://https://" in b or ".knox-demand.pages.dev.knox-demand.pages.dev" in b:
            out["urlbug"]=True
        try:
            j=json.loads(b); out["ld_ok"]+=1
            if isinstance(j,dict):
                out["types"].append(j.get("@type"))
                if j.get("@type")=="FAQPage":
                    out["qa"]=len(j.get("mainEntity") or [])
                if j.get("@type")=="Article":
                    f=[k for k in ["headline","author","datePublished","dateModified"] if j.get(k)]
                    out["article_fields"]=len(f)
        except Exception:
            out["ld_bad"]+=1
    return out

req=urllib.request.Request(BASE+"/search-index.json", headers={"User-Agent":UA})
idx=json.load(urllib.request.urlopen(req, timeout=60))["pages"]
slugs=[p["slug"] for p in idx]
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    for r in ex.map(lambda s: analyze(*get(s)), slugs):
        rows.append(r)
# search.html
rows.append(analyze("search.html", *get("search.html")[1:]))

print("total rows:", len(rows))
print("status:", {s: sum(1 for r in rows if r["status"]==s) for s in sorted({str(r["status"]) for r in rows})})
print("title missing:", sum(1 for r in rows if not r["title"]))
print("h1 != 1:", [(r["slug"], r["h1"]) for r in rows if r["h1"]!=1])
print("meta missing:", [(r["slug"], r["meta_len"]) for r in rows if not r["meta"]])
print("meta 150-160:", [(r["slug"], r["meta_len"]) for r in rows if 150 <= r["meta_len"] <= 160])
print("meta <150 (incl missing):", sum(1 for r in rows if r["meta_len"] < 150))
print("urlbug:", [r["slug"] for r in rows if r["urlbug"]])
print("ld bad:", sum(r["ld_bad"] for r in rows))
print("canonical missing:", sum(1 for r in rows if not r["can"]))
print("root types:", {t: sum(1 for r in rows if t in r["types"]) for t in ["Article","FAQPage","Organization","SearchPage","SearchAction"]})
print("FAQ pages with qa==0:", [(r["slug"], r["qa"]) for r in rows if "FAQPage" in r["types"] and r["qa"]==0])
print("Article pages with <4 fields:", [(r["slug"], r["article_fields"]) for r in rows if "Article" in r["types"] and r["article_fields"]<4][:20])
print("in-index search.html:", "search.html" in slugs)

with open("_cron_final.json","w",encoding="utf-8") as f:
    json.dump(rows, f, indent=1, ensure_ascii=False)