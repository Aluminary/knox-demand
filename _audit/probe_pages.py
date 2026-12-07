import json, re, sys, urllib.request, urllib.error, hashlib
from concurrent.futures import ThreadPoolExecutor

BASE = sys.argv[1]
PATHS = sys.argv[2:] or ["/", "/about.html", "/browse.html", "/page01-afford.html", "/page19-bed-bug-bites.html", "/search-index.json", "/robots.txt", "/sitemap.xml"]

def fetch(path):
    url = BASE + ("" if path == "/" else "/" + path.lstrip("/"))
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"})
        with urllib.request.urlopen(req, timeout=30) as r:
            b = r.read()
            return url, r.status, b, dict(r.headers)
    except urllib.error.HTTPError as e:
        return url, e.code, b"", {}
    except Exception as e:
        return url, "ERR", repr(e).encode(), {}

def parse(url, status, b, headers, path):
    out = {"url": url, "status": status, "bytes": len(b)}
    out["ct"] = headers.get("content-type", "")
    out["xrobots"] = headers.get("x-robots-tag", "")
    if not isinstance(b, (bytes, bytearray)) or not b:
        out["err"] = "no body"
        return out
    h = b.decode("utf-8", "ignore")
    t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    out["title"] = re.sub(r"\s+", " ", t.group(1)).strip() if t else None
    d = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S | re.I)
    if not d:
        d = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']', h, re.S | re.I)
    out["desc"] = re.sub(r"\s+", " ", d.group(1)).strip() if d else None
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    if h1:
        out["h1"] = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h1.group(1))).strip()
    else:
        out["h1"] = None
    out["h1_count"] = len(re.findall(r"<h1[ >]", h, re.I))
    ld = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', h, re.S | re.I)
    types, invalid = [], 0
    for block in ld:
        try:
            obj = json.loads(block.strip())
        except Exception:
            invalid += 1
            continue
        nodes = [obj]
        if isinstance(obj, dict) and "@graph" in obj:
            nodes = [obj] + obj["@graph"]
        elif isinstance(obj, list):
            nodes = obj
        for n in nodes:
            if isinstance(n, dict) and n.get("@type"):
                t2 = n["@type"]
                types.extend(t2 if isinstance(t2, list) else [t2])
    out["ld_blocks"] = len(ld)
    out["ld_types"] = types
    out["ld_invalid"] = invalid
    if path.endswith(".json"):
        try:
            j = json.loads(h)
            out["si_pages"] = len(j.get("pages", []))
            out["si_empty_desc"] = sum(1 for p in j.get("pages", []) if not p.get("description"))
            out["si_no_id"] = sum(1 for p in j.get("pages", []) if not p.get("id"))
            out["si_unique"] = len({p.get("slug") for p in j.get("pages", [])})
        except Exception as e:
            out["si_err"] = repr(e)[:100]
    if path in ("/robots.txt", "/sitemap.xml"):
        out["body_head"] = h[:160].replace("\n", " ")
    out["md5"] = hashlib.md5(b).hexdigest()
    return out

items = [(p,) for p in PATHS]
with ThreadPoolExecutor(max_workers=8) as ex:
    for r in ex.map(lambda x: parse(*fetch(*x), x[0]), items):
        print(json.dumps(r, ensure_ascii=False))
