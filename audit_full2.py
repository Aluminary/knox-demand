import os, re, json, glob, html as H
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
FILES = sorted(os.path.basename(f) for f in glob.glob("*.html"))
HOME_HTML = open("live_home.html", "rb").read()

def get(path, timeout=25):
    req = urllib.request.Request(BASE + "/" + path, headers={"User-Agent": "Mozilla/5.0 (SEO audit)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return -1, repr(e).encode()

def txt(s):
    return re.sub(r"\s+", " ", s).strip()

TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
DESC_RE = re.compile(r'<meta[^>]+name=["\']description["\'][^>]*>', re.I)
H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S | re.I)
SCHEMA_RE = re.compile(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', re.S | re.I)
TAG_RE = re.compile(r"<[^>]+>")

def meta_content(tag):
    m = re.search(r'content=["\'](.*?)["\']', tag, re.S)
    return H.unescape(m.group(1)).strip() if m else ""

def parse(body):
    t = body.decode("utf-8", "replace")
    mt = TITLE_RE.search(t)
    title = H.unescape(mt.group(1)).strip() if mt else ""
    md = ""
    for m in DESC_RE.finditer(t):
        v = meta_content(m.group(0))
        if v:
            md = v
            break
    mh = H1_RE.search(t)
    h1 = txt(TAG_RE.sub(" ", mh.group(1))) if mh else ""
    types, broken = [], False
    for sm in SCHEMA_RE.finditer(t):
        raw = sm.group(1).strip()
        if not raw:
            continue
        try:
            obj = json.loads(raw)
            if isinstance(obj, dict):
                types.append(obj.get("@type", "?"))
            elif isinstance(obj, list):
                for o in obj:
                    if isinstance(o, dict):
                        types.append(o.get("@type", "?"))
        except Exception:
            broken = True
    return {
        "title": title, "desc": md, "h1": h1,
        "schema": types, "schema_broken": broken,
        "is_home": body == HOME_HTML,
    }

def audit(slug):
    code, body = get(slug)
    if code != 200:
        return {"slug": slug, "http": code, "len": len(body), "error": True}
    p = parse(body)
    p.update({"slug": slug, "http": code, "len": len(body)})
    return p

out = {}
with ThreadPoolExecutor(max_workers=24) as ex:
    for i, r in enumerate(ex.map(audit, FILES), 1):
        out[r["slug"]] = r
        if i % 200 == 0:
            print("progress", i, flush=True)

json.dump(out, open("audit_live2.json", "w"))

from collections import Counter
print("pages:", len(out))
print("http:", Counter(r["http"] for r in out.values()))
print("fallback(homepage HTML):", sum(1 for r in out.values() if r.get("is_home")))
print("missing title:", sum(1 for r in out.values() if r.get("http") == 200 and not r.get("title")))
print("missing meta:", sum(1 for r in out.values() if r.get("http") == 200 and not r.get("desc")))
print("missing h1:", sum(1 for r in out.values() if r.get("http") == 200 and not r.get("h1")))
print("no schema:", sum(1 for r in out.values() if r.get("http") == 200 and not r.get("schema")))
print("broken schema json:", sum(1 for r in out.values() if r.get("schema_broken")))
print("fallback slugs:", [s for s, r in out.items() if r.get("is_home")][:30])
print("non-200:", [(s, r["http"]) for s, r in out.items() if r["http"] != 200][:20])