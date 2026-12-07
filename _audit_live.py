import json, os, re, sys, html, hashlib, csv, time
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
OUTDIR = os.path.dirname(os.path.abspath(__file__))


def norm(s):
    return re.sub(r"\s+", " ", html.unescape(s or "")).strip()


def fetch(slug, timeout=30):
    url = BASE + ("/" if slug in ("", "/") else "/" + slug.lstrip("/"))
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json;q=0.9,*/*;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(500000)
            return r.status, r.geturl(), body
    except urllib.error.HTTPError as e:
        try:
            body = e.read(500000)
        except Exception:
            body = b""
        return e.code, url, body
    except Exception as e:
        return 0, url, str(e).encode()


def analyze(slug):
    st, final, body = fetch(slug)
    row = {"slug": slug, "http": st, "final": final.replace(BASE, ""), "status": "FAIL"}
    if isinstance(body, bytes):
        row["bytes"] = len(body)
        row["sha"] = hashlib.sha256(body).hexdigest()[:12]
        h = body.decode("utf-8", "ignore")
    else:
        row["bytes"] = 0
        row["sha"] = ""
        h = ""
    title = ""
    m = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    if m:
        title = norm(re.sub(r"<[^>]+>", "", m.group(1)))
    row["title"] = title
    row["tlen"] = len(title)
    descs = []
    for tag in re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I):
        cm = re.search(r'content=["\'](.*?)["\']', tag, re.S | re.I)
        if cm:
            descs.append(norm(cm.group(1)))
    # bare/broken description attr (name= without quotes)
    bare = len(re.findall(r'(?<![\w-])name\s*=\s*["\']description["\']', h, re.I)) - len(descs)
    row["desc"] = descs[0] if descs else ""
    row["dlen"] = len(descs[0]) if descs else 0
    row["desc_count"] = len(descs)
    row["bare_desc"] = max(bare, 0)
    h1s = [norm(re.sub(r"<[^>]+>", "", x)) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)]
    row["h1n"] = len(h1s)
    row["h1"] = h1s[0] if h1s else ""
    lds = re.findall(r'<script[^>]*type=["\']?application/ld\+json["\']?[^>]*>(.*?)</script>', h, re.S | re.I)
    ok = bad = 0
    types = []
    for b in lds:
        try:
            o = json.loads(b.strip())
            arr = o if isinstance(o, list) else [o]
            for x in arr:
                if isinstance(x, dict):
                    ok += 1
                    t = x.get("@type")
                    if isinstance(t, list):
                        types += [str(y) for y in t]
                    elif t:
                        types.append(str(t))
        except Exception:
            bad += 1
    row["ld_count"] = len(lds)
    row["ld_ok"] = ok
    row["ld_bad"] = bad
    row["ld_types"] = ";".join(dict.fromkeys(types))
    can = re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>', h, re.I)
    can_href = ""
    for tag in can:
        cm = re.search(r'href=["\'](.*?)["\']', tag, re.S | re.I)
        if cm:
            can_href = cm.group(1)
            break
    row["canon"] = can_href
    row["canon_ok"] = can_href.startswith(BASE) or can_href in ("",)
    row["imgs"] = len(re.findall(r"<img[\s>]", h, re.I))
    return row


def main():
    sitemap = open("content/sitemap.xml", encoding="utf-8", errors="ignore").read()
    urls = re.findall(r"<loc>([^<]+)</loc>", sitemap)
    slugs = []
    for u in urls:
        p = u.split("knox-demand.pages.dev")[-1]
        p = p.split("?")[0].split("#")[0]
        if p in ("", "/"):
            p = "index.html"
        slugs.append(p.lstrip("/"))
    # dedupe preserve order
    seen = set()
    uniq = []
    for s in slugs:
        if s not in seen:
            seen.add(s)
            uniq.append(s)
    print("sitemap pages:", len(uniq))
    rows = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(analyze, s): s for s in uniq}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                rows.append(f.result())
            except Exception as e:
                rows.append({"slug": futs[f], "http": 0, "status": "FAIL", "error": str(e)})
            if i % 50 == 0:
                print("...", i, "done", round(time.time() - t0, 1), "s", flush=True)
    rows.sort(key=lambda r: r["slug"])
    with open(os.path.join(OUTDIR, "live_audit.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("rows:", len(rows), "elapsed", round(time.time() - t0, 1))
    print("non200:", sum(1 for r in rows if r["http"] != 200))
    print("generic homepage:", sum(1 for r in rows if r.get("title", "").startswith("Knox Demand | Every Homeowner Question") or r.get("h1", "").startswith("Every Homeowner Question,")))
    print("title 50-60:", sum(1 for r in rows if 50 <= r.get("tlen", 0) <= 60))
    print("title <50:", sum(1 for r in rows if r.get("tlen", 0) < 50), ">60:", sum(1 for r in rows if r.get("tlen", 0) > 60))
    print("h1 != 1:", sum(1 for r in rows if r.get("h1n") != 1))
    print("desc 150-160:", sum(1 for r in rows if 150 <= r.get("dlen", 0) <= 160))
    print("desc <150:", sum(1 for r in rows if r.get("dlen", 0) < 150), ">160:", sum(1 for r in rows if r.get("dlen", 0) > 160))
    print("no schema:", sum(1 for r in rows if r.get("ld_count", 0) == 0), "invalid schema:", sum(1 for r in rows if r.get("ld_bad", 0) > 0))
    print("no canonical:", sum(1 for r in rows if not r.get("canon")))
    print("distinct content hashes:", len({r.get("sha") for r in rows if r.get("sha")}))


if __name__ == "__main__":
    main()
