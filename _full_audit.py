import urllib.request, urllib.error, re, json, os, sys, hashlib, time
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:\Users\Nathans first comput\knox"
OUT = os.path.join(ROOT, "_audit_results.jsonl")
HOMEPAGE_HASH = "456ab01a24aeefa9f62c957c662dbdfb"

def clean(s):
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&quot;", '"').replace("&#39;", "'").replace("&mdash;", "—")
    return re.sub(r"\s+", " ", s).strip()

def local_url(fn):
    if fn == "index.html":
        return "/"
    if fn in ("about.html", "glossary.html", "search.html"):
        return "/" + fn
    if fn.startswith("page") and fn.endswith(".html"):
        return "/" + fn[:-5]
    return "/" + fn

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        body = r.read(1200000)
        headers = {k.lower(): v for k, v in r.headers.items()}
        return r.getcode(), r.geturl(), body, headers

def parse(body):
    html = body.decode("utf-8", "replace")
    t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\'][^>]*>', html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    ld = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
    ok, bad = 0, []
    types = []
    for i, block in enumerate(ld):
        try:
            obj = json.loads(block)
            ok += 1
            if isinstance(obj, dict):
                types.append(obj.get("@type") or obj.get("@type") or "Unknown")
            else:
                types.append("Array")
        except Exception as e:
            bad.append(str(e)[:80])
    return {
        "html": html,
        "title": clean(t.group(1)) if t else "",
        "meta": clean(m.group(1)) if m else "",
        "h1": clean(h1.group(1)) if h1 else "",
        "ld_count": len(ld),
        "ld_ok": ok,
        "ld_bad": bad,
        "ld_types": types,
        "bytes": len(html),
        "sha": hashlib.md5(body).hexdigest(),
    }

def one(fn):
    url = BASE + local_url(fn)
    rec = {"file": fn, "url": local_url(fn), "checked": time.time()}
    try:
        code, final, body, headers = fetch(url)
        rec["http"] = code
        rec["final"] = final.replace(BASE, "")
        rec["x_robots"] = headers.get("x-robots-tag", "")
        rec["content_type"] = headers.get("content-type", "")
        p = parse(body)
        rec.update({k: p[k] for k in ("title", "meta", "h1", "ld_count", "ld_ok", "ld_bad", "ld_types", "bytes", "sha")})
        rec["fallback"] = (p["sha"] == HOMEPAGE_HASH) or (
            p["title"] == "Knox Demand | Every Homeowner Question, Answered" and p["h1"] == "Every Homeowner Question, Answered — in Plain English."
        )
        rec["ok"] = (code == 200 and not rec["fallback"])
        rec["status"] = "OK" if rec["ok"] else ("FALLBACK" if rec["fallback"] else "HTTP_%s" % code)
    except urllib.error.HTTPError as e:
        rec.update({"http": e.code, "status": "HTTP_%s" % e.code, "fallback": False, "ok": False})
    except Exception as e:
        rec.update({"http": None, "status": "ERR: " + str(e)[:120], "fallback": False, "ok": False})
    return rec

def main():
    files = sorted(f for f in os.listdir(ROOT) if f.endswith(".html"))
    # exclude obvious non-page artifacts
    exclude = {"probe_live.html", "live_home.html", "home.html", "site-deployment.html", "dummy_check.html"}
    files = [f for f in files if f not in exclude]
    print("files to audit:", len(files))
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT, encoding="utf-8"):
            try:
                done.add(json.loads(line)["file"])
            except Exception:
                pass
    files = [f for f in files if f not in done]
    print("remaining:", len(files))
    with open(OUT, "a", encoding="utf-8") as out, ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(one, f): f for f in files}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                rec = fut.result()
            except Exception as e:
                rec = {"file": futs[fut], "status": "ERR: " + str(e)[:120]}
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            out.flush()
            if i % 100 == 0:
                print(i, "/", len(files), rec.get("status"), rec.get("file"), flush=True)

if __name__ == "__main__":
    main()
