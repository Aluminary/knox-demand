import json, re, os, sys, urllib.request, urllib.error, socket
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor

HOST = "https://5cd66aa1.knox-demand.pages.dev"
d = json.load(open("_audit_run/si.json", encoding="utf-8"))
pages = d.get("pages", [])

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_meta = False
        self.title = ""
        self.meta_desc = []
        self.h1 = []
        self.jsonld = []
        self._h1buf = []
        self._in_h1 = False
        self._in_jsonld = False
        self._ldbuf = []
        self._ldtype = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and a.get("name", "").lower() == "description":
            self.meta_desc.append(a.get("content", ""))
        elif tag == "meta" and a.get("property", "").lower() == "og:description":
            pass
        elif tag == "h1":
            self._in_h1 = True
            self._h1buf = []
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._in_jsonld = True
            self._ldbuf = []
            self._ldtype = a.get("data-type") or ""
    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h1":
            self._in_h1 = False
            self.h1.append(" ".join("".join(self._h1buf).split()))
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld.append("".join(self._ldbuf))
    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self._in_h1:
            self._h1buf.append(data)
        if self._in_jsonld:
            self._ldbuf.append(data)

def fetch(path):
    url = HOST + path
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEOCheck/1.0)"})
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read().decode("utf-8", "replace")
            return r.status, body
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return -1, str(e)[:80]

def analyze(path):
    status, body = fetch(path)
    p = P()
    try:
        p.feed(body)
    except Exception:
        pass
    title = " ".join(p.title.split())
    meta = p.meta_desc[0] if p.meta_desc else ""
    h1 = p.h1[0] if p.h1 else ""
    schemas = []
    for ld in p.jsonld:
        try:
            obj = json.loads(ld)
        except Exception:
            schemas.append(("INVALID", ""))
            continue
        if isinstance(obj, dict):
            t = obj.get("@type") or obj.get("type") or "?"
            if isinstance(t, list):
                t = "/".join(map(str, t))
            schemas.append((t, obj.get("name") or obj.get("@id") or ""))
        else:
            schemas.append(("LIST", str(len(obj))))
    # duplicate check
    dups = []
    if len(p.meta_desc) > 1:
        dups.append(f"meta desc x{len(p.meta_desc)}")
    return {
        "path": path,
        "status": status,
        "title": title,
        "meta": meta,
        "h1": h1,
        "schemas": schemas,
        "n_jsonld": len(p.jsonld),
        "dups": dups,
    }

paths = []
for p in pages:
    s = p.get("slug", "")
    if s in ("index.html", ""):
        paths.append("/")
    else:
        paths.append("/" + s.lstrip("/"))

print("checking", len(paths), "live pages...")
results = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, (p, r) in enumerate(zip(pages, ex.map(analyze, paths)), 1):
        r["slug"] = p.get("slug")
        results.append(r)
        if i % 100 == 0:
            print(f"  {i}/{len(paths)}", flush=True)

json.dump(results, open("_audit_run/live_meta.json", "w", encoding="utf-8"), indent=1)
print("done. total:", len(results))