import urllib.request, urllib.error, re, json, os, time, hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:\Users\Nathans first comput\knox"
OUT = os.path.join(ROOT, "_deep_results.jsonl")
HOMEPAGE_SHA = "456ab01a24aeefa9f62c957c662dbdfb"

def clean(s):
    if not s: return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&quot;", '"').replace("&#39;", "'").replace("&mdash;", "—")
    return re.sub(r"\s+", " ", s).strip()

def text_words(html):
    # remove script/style
    h = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
    h = re.sub(r"(?s)<[^>]+>", " ", h)
    h = clean(h)
    return len(h.split())

def analyze(html):
    t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\'][^>]*>', html, re.S | re.I)
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    canonical = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html, re.S | re.I)
    ogurl = re.search(r'<meta[^>]+property=["\']og:url["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    robots = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    lds = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
    types, bad = [], 0
    for b in lds:
        try:
            obj = json.loads(b)
            stack = [obj]
            while stack:
                o = stack.pop()
                if isinstance(o, dict):
                    ty = o.get("@type")
                    if isinstance(ty, str): types.append(ty)
                    elif isinstance(ty, list): types.extend([x for x in ty if isinstance(x, str)])
                    for v in o.values():
                        if isinstance(v, (dict, list)): stack.append(v)
                elif isinstance(o, list):
                    stack.extend(o)
        except Exception:
            bad += 1
    s = json.dumps(lds, ensure_ascii=False)
    return {
        "title": clean(t.group(1)) if t else "",
        "meta": clean(m.group(1)) if m else "",
        "h1": clean(h1s[0]) if h1s else "",
        "h1_count": len(h1s),
        "canonical": clean(canonical.group(1)) if canonical else "",
        "og_url": clean(ogurl.group(1)) if ogurl else "",
        "meta_robots": clean(robots.group(1)) if robots else "",
        "ld_count": len(lds),
        "ld_types": types,
        "ld_bad": bad,
        "malformed_url": bool(re.search(r"https://https://", s, re.I)),
        "old_deploy": bool(re.search(r"01fc8521|49ac77ed|e70725fe|a2d8cfc8|5cd66aa1", s, re.I)),
        "words": text_words(html),
        "sha": hashlib.md5(html.encode("utf-8")).hexdigest(),
    }

def one(file):
    if file == "index.html":
        url = BASE + "/"
    elif file in ("about.html", "glossary.html", "search.html"):
        url = BASE + "/" + file
    else:
        url = BASE + "/" + file[:-5]
    rec = {"file": file, "url": url}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"})
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read(1200000)
            rec["http"] = r.getcode()
            rec["final"] = r.geturl().replace(BASE, "")
            rec["x_robots"] = r.headers.get("x-robots-tag", "")
            html = body.decode("utf-8", "replace")
        rec.update(analyze(html))
        rec["fallback"] = (rec["sha"] == HOMEPAGE_SHA) or (
            rec["title"] == "Knox Demand | Every Homeowner Question, Answered"
            and rec["h1"] == "Every Homeowner Question, Answered — in Plain English."
        )
        rec["status"] = "FALLBACK" if rec["fallback"] else ("OK" if rec["http"] == 200 else "HTTP_%s" % rec["http"])
    except Exception as e:
        rec.update({"http": None, "status": "ERR: " + str(e)[:120]})
    return rec

def main():
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "_audit_results.jsonl"), encoding="utf-8") if l.strip()]
    files = [r["file"] for r in rows if r.get("ok") or r["file"] == "index.html"]
    print("deep audit pages:", len(files))
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT, encoding="utf-8"):
            try: done.add(json.loads(line)["file"])
            except Exception: pass
    files = [f for f in files if f not in done]
    print("remaining:", len(files))
    with open(OUT, "a", encoding="utf-8") as out, ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(one, f): f for f in files}
        for i, fut in enumerate(as_completed(futs), 1):
            try: rec = fut.result()
            except Exception as e: rec = {"file": futs[fut], "status": "ERR: " + str(e)[:120]}
            out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
            if i % 100 == 0: print(i, "/", len(files), rec.get("status"), rec.get("file"), flush=True)

if __name__ == "__main__":
    main()
