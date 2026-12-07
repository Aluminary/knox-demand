import json, os, re, sys, csv
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
OUT = "C:/Users/Nathans first comput/AppData/Local/hermes/cache/scratch/audit_final.csv"
SRCS = "C:/Users/Nathans first comput/AppData/Local/hermes/cache/scratch/audit_final.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

def fetch(path, timeout=25):
    url = BASE + "/" + path.lstrip("/")
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read(400000).decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:
        return 0, url, ""

def strip(s):
    return re.sub(r"\s+", " ", s or "").strip()

def audit(slug):
    st, final, html = fetch(slug)
    if not html:
        return {"slug": slug, "http": st, "err": "no-body"}
    title = ""
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    if m: title = strip(re.sub(r"<[^>]+>", "", m.group(1)))
    h1s = [strip(re.sub(r"<[^>]+>", "", x)) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)]
    h1 = h1s[0] if h1s else ""
    # descriptions: proper meta vs bare (broken) attribute
    proper = re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I)
    bare = len(re.findall(r'(?<!<)name=["\']description["\']', html, re.I))
    descs = []
    for tag in proper:
        cm = re.search(r'content=["\'](.*?)["\']', tag, re.S)
        if cm: descs.append(strip(cm.group(1)))
    # canonical
    can = re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>', html, re.I)
    can_href = ""
    for tag in can:
        cm = re.search(r'href=["\'](.*?)["\']', tag, re.S)
        if cm: can_href = cm.group(1); break
    # json-ld
    lds = re.findall(r'<script[^>]*type=["\']?application/ld\+json["\']?[^>]*>(.*?)</script>', html, re.S | re.I)
    ld_ok = 0; ld_types = []; ld_bad = 0
    for block in lds:
        try:
            obj = json.loads(block.strip())
            arr = obj if isinstance(obj, list) else [obj]
            for o in arr:
                if isinstance(o, dict):
                    t = o.get("@type")
                    if isinstance(t, list): ld_types += [str(x) for x in t]
                    elif t: ld_types.append(str(t))
            ld_ok += 1
        except Exception:
            ld_bad += 1
    return {
        "slug": slug, "http": st, "final": final.replace(BASE, ""),
        "title": title, "tlen": len(title),
        "h1n": len(h1s), "h1": h1,
        "desc_count": len(proper), "desc": descs[0] if descs else "", "dlen": len(descs[0]) if descs else 0,
        "bare_desc": bare, "desc_tags_total": len(proper) + bare,
        "canon": can_href, "canon_ok": can_href.startswith(BASE),
        "ld_count": len(lds), "ld_ok": ld_ok, "ld_bad": ld_bad, "ld_types": ";".join(ld_types[:4]),
        "imgs": len(re.findall(r"<img[\s>]", html, re.I)),
        "og_type": len(re.findall(r'<meta[^>]+property=["\']og:type["\'][^>]*>', html, re.I)),
        "bytes": len(html),
    }

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "index":
        st, final, body = fetch("search-index.json")
        print("status", st, "bytes", len(body), "ctype-final", final)
        try:
            d = json.loads(body)
            pages = d.get("pages", [])
            print("pages:", len(pages))
            print("unique slugs:", len({p["slug"] for p in pages}))
            print("with desc:", sum(1 for p in pages if p.get("description")), "without:", sum(1 for p in pages if not p.get("description")))
            print("with keywords:", sum(1 for p in pages if p.get("keywords")), "with body_kw:", sum(1 for p in pages if p.get("body_keywords")))
            ids = [p.get("id") for p in pages]
            print("ids: n=", len(ids), "distinct=", len({i for i in ids if i is not None}), "none=", sum(1 for i in ids if i is None))
            print("max id:", max((i for i in ids if isinstance(i, int)), default=None))
        except Exception as e:
            print("parse err", e, body[:200])
        sys.exit(0)
    if mode == "files":
        files = sorted(f for f in os.listdir("content") if f.endswith(".html"))
    else:
        files = [mode]
    print("pages:", len(files))
    with ThreadPoolExecutor(max_workers=12) as ex:
        rows = list(ex.map(audit, files))
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    json.dump(rows, open(SRCS, "w"), indent=1)
    def cnt(pred): return sum(1 for r in rows if pred(r))
    print("rows:", len(rows))
    print("non200:", cnt(lambda r: r["http"] != 200))
    print("homepage-fallback (title=generic & no desc&no ld):", cnt(lambda r: "Every Homeowner Question, Answered" in r["title"] and r["desc"] == ""))
    print("title empty:", cnt(lambda r: not r["title"]))
    print("tlen<50:", cnt(lambda r: r["tlen"] < 50), "tlen>60:", cnt(lambda r: r["tlen"] > 60))
    print("h1n!=1:", cnt(lambda r: r["h1n"] != 1))
    print("no proper desc:", cnt(lambda r: r["desc"] == ""))
    print("bare(broken) desc tags:", cnt(lambda r: r["bare_desc"] > 0))
    print("desc count != 1:", cnt(lambda r: r["desc_count"] != 1))
    print("no canonical:", cnt(lambda r: not r["canon"]), "canon not base:", cnt(lambda r: r["canon"] and not r["canon_ok"]))
    print("ld_count==0:", cnt(lambda r: r["ld_count"] == 0), "ld_bad>0:", cnt(lambda r: r["ld_bad"] > 0), "ld ok:", cnt(lambda r: r["ld_ok"] > 0))
    print("imgs==0:", cnt(lambda r: r["imgs"] == 0))
    print("og_type==0:", cnt(lambda r: r["og_type"] == 0))
    print("final != /slug:", cnt(lambda r: r["final"] and r["final"] != "/" + r["slug"]))
    print("wrote", OUT)