import json, os, re, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
OUT = "C:/Users/Nathans first comput/knox/_audit_1204.csv"

files = sorted({f for f in os.listdir(".") if f.endswith(".html")})
urls = [f for f in files if f.startswith("page")] + ["index.html", "about.html", "glossary.html", "about", "glossary"]
urls = list(dict.fromkeys(urls))
print("urls to test:", len(urls), flush=True)

HOMEPAGE_TITLE = None
cache = {}

def fetch(path):
    url = BASE + "/" + path
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-audit/1.0)"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return path, r.status, r.geturl(), r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return path, e.code, url, ""
    except Exception as e:
        return path, "ERR", url, str(e)

def parse(html):
    if not html:
        return {}
    def grp(pat, flags=re.S | re.I):
        m = re.search(pat, html, flags)
        return m.group(1).strip() if m else ""
    title = re.sub(r"\s+", " ", grp(r"<title[^>]*>(.*?)</title>"))
    desc = grp(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', re.I)
    if not desc:
        desc = grp(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\' ]', re.I)
    h1 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", grp(r"<h1[^>]*>(.*?)</h1>")))
    blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
    valid = 0
    types = []
    for b in blocks:
        try:
            obj = json.loads(b.strip())
            valid += 1
            if isinstance(obj, dict):
                types.append(obj.get("@type"))
        except Exception:
            pass
    return {"title": title, "desc": desc, "h1": h1, "jsonld": len(blocks), "jsonld_valid": valid, "types": types}

def work(path):
    if path == "index.html":
        path_url = ""
    else:
        path_url = path
    pth, st, final, html = fetch(path_url)
    p = parse(html)
    if not p:
        p = {"title": "", "desc": "", "h1": "", "jsonld": 0, "jsonld_valid": 0, "types": []}
    p["status"] = st
    p["final"] = final
    p["path"] = path
    return p

results = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(work, urls)):
        results.append(r)
        if (i + 1) % 100 == 0:
            print("done", i + 1, flush=True)

home = next((r for r in results if r["path"] == "index.html"), None)
home_title = home["title"] if home else ""
print("homepage title:", repr(home_title))

for r in results:
    r["fallback"] = bool(home_title) and r["path"] != "index.html" and r["title"] == home_title
    r["ok_http"] = r["status"] == 200
    r["has_title"] = bool(r["title"])
    r["has_desc"] = len(r["desc"]) > 40
    r["has_h1"] = bool(r["h1"])
    r["schema_ok"] = r["jsonld_valid"] > 0
    r["title_len"] = len(r["title"])
    r["desc_len"] = len(r["desc"])

with open(OUT, "w", newline="", encoding="utf-8") as f:
    import csv
    w = csv.DictWriter(f, fieldnames=["path", "status", "fallback", "title", "title_len", "desc", "desc_len", "h1", "jsonld", "jsonld_valid", "types", "final"])
    w.writeheader()
    for r in results:
        w.writerow({k: r.get(k, "") for k in ["path", "status", "fallback", "title", "title_len", "desc", "desc_len", "h1", "jsonld", "jsonld_valid", "types", "final"]})

print("saved", OUT)
print("total", len(results))
print("fallbacks:", sum(1 for r in results if r["fallback"]))
print("non-200:", [(r["path"], r["status"]) for r in results if not r["ok_http"]][:20])
print("no title:", sum(1 for r in results if not r["has_title"]))
print("no desc:", sum(1 for r in results if not r["has_desc"]))
print("no h1:", sum(1 for r in results if not r["has_h1"]))
print("no valid schema:", sum(1 for r in results if not r["schema_ok"]))