import re, os, json, html, hashlib, csv, time
import urllib.request, urllib.error
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
OUTDIR = os.path.dirname(os.path.abspath(__file__))


def norm(s):
    return re.sub(r"\s+", " ", html.unescape(s or "")).strip()


def fetch_once(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json;q=0.9,*/*;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read(600000), r.headers.get("Location", "")
    except urllib.error.HTTPError as e:
        try:
            body = e.read(600000)
        except Exception:
            body = b""
        return e.code, url, body, e.headers.get("Location", "") if e.headers else ""
    except Exception as e:
        return 0, url, str(e).encode(), ""


def fetch_follow(url, max_hops=4):
    """Return (initial_status, final_url, final_status, body). Follows manually so redirects are visible."""
    cur = url
    initial = None
    st, fin, body = 0, url, b""
    for _ in range(max_hops + 1):
        st, fin, body, loc = fetch_once(cur)
        if initial is None:
            initial = st
        if st in (301, 302, 303, 307, 308):
            if not loc:
                break
            from urllib.parse import urljoin
            cur = urljoin(cur, loc)
            continue
        return initial, cur, st, body
    return initial, cur, st, body


def parse_html(h):
    row = {}
    m = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    row["title"] = norm(re.sub(r"<[^>]+>", "", m.group(1))) if m else ""
    row["tlen"] = len(row["title"])
    descs = []
    for tag in re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I):
        cm = re.search(r'content=["\'](.*?)["\']', tag, re.S | re.I)
        if cm:
            descs.append(norm(cm.group(1)))
    row["desc"] = descs[0] if descs else ""
    row["dlen"] = len(descs[0]) if descs else 0
    row["desc_count"] = len(descs)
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
    row["canon_ok"] = bool(can_href)
    row["imgs"] = len(re.findall(r"<img[\s>]", h, re.I))
    row["sha"] = hashlib.sha256(h.encode("utf-8", "ignore")).hexdigest()[:12]
    row["bytes"] = len(h)
    return row


def audit(slug):
    url = BASE + ("/" if slug in ("", "/") else "/" + slug.lstrip("/"))
    initial, final, fst, body = fetch_follow(url)
    row = {"slug": slug, "http": initial, "final": final.replace(BASE, ""), "final_http": fst, "status": "FAIL"}
    if isinstance(body, bytes) and body:
        h = body.decode("utf-8", "ignore")
        row.update(parse_html(h))
        row["bytes"] = len(body)
        if fst == 200:
            row["status"] = "OK"
    else:
        row.update({"title": "", "tlen": 0, "desc": "", "dlen": 0, "desc_count": 0, "h1n": 0, "h1": "",
                    "ld_count": 0, "ld_ok": 0, "ld_bad": 0, "ld_types": "", "canon": "", "canon_ok": False,
                    "imgs": 0, "sha": "", "bytes": len(body) if isinstance(body, bytes) else 0})
    return row


def main():
    files = sorted(f for f in os.listdir("content") if f.endswith(".html"))
    print("pages:", len(files))
    rows = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(audit, s): s for s in files}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                rows.append(f.result())
            except Exception as e:
                rows.append({"slug": futs[f], "http": 0, "final_http": 0, "status": "FAIL", "error": str(e)})
            if i % 100 == 0:
                print("...", i, round(time.time() - t0, 1), "s", flush=True)
    rows.sort(key=lambda r: r["slug"])
    with open(os.path.join(OUTDIR, "audit_5cd66aa1_full.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("rows:", len(rows), "elapsed", round(time.time() - t0, 1))
    print("initial 200:", sum(1 for r in rows if r["http"] == 200))
    print("initial non-200:", [(r["slug"], r["http"]) for r in rows if r["http"] != 200])
    print("final 200:", sum(1 for r in rows if r["final_http"] == 200))
    print("redirects (initial != final):", [(r["slug"], r["http"], r["final"]) for r in rows if r["final"].lstrip("/") != r["slug"] and r["http"] != 200][:10])
    print("generic homepage:", sum(1 for r in rows if r.get("title", "").startswith("Knox Demand | Every Homeowner Question") and r["slug"] not in ("index.html",)))
    print("search.html H1:", next((r["h1n"] for r in rows if r["slug"] == "search.html"), None))
    print("title 50-60:", sum(1 for r in rows if 50 <= r.get("tlen", 0) <= 60))
    print("title <50:", sum(1 for r in rows if r.get("tlen", 0) < 50))
    print("desc 150-160:", sum(1 for r in rows if 150 <= r.get("dlen", 0) <= 160))
    print("desc <150:", sum(1 for r in rows if r.get("dlen", 0) < 150))
    print("no schema:", sum(1 for r in rows if r.get("ld_count", 0) == 0))
    print("invalid schema:", sum(1 for r in rows if r.get("ld_bad", 0) > 0))
    print("no canonical:", sum(1 for r in rows if not r.get("canon")))
    print("h1 != 1:", [(r["slug"], r["h1n"]) for r in rows if r.get("h1n") != 1])


if __name__ == "__main__":
    main()
