import csv, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse, urljoin
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:\Users\Nathans first comput\knox"
os.chdir(ROOT)

# page list: use the 694 audited paths plus search.html if missing
rows0 = list(csv.DictReader(open("_audit_5cd66aa1.csv", encoding="utf-8-sig")))
paths = [r["path"] for r in rows0]
if "/search.html" not in paths:
    paths.append("/search.html")
if "/index.html" not in paths:
    paths.append("/index.html")

urls = [BASE + p if p.startswith("/") else p for p in paths]

def clean(s):
    return re.sub(r"\s+", " ", (s or "")).strip()

def ld_types(html):
    soup = BeautifulSoup(html, "html.parser")
    blocks = soup.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()})
    valid = 0
    bad = 0
    types = []
    for b in blocks:
        raw = b.string or b.get_text() or ""
        raw = raw.strip()
        if not raw:
            bad += 1
            continue
        try:
            data = json.loads(raw)
        except Exception:
            bad += 1
            continue
        valid += 1
        if isinstance(data, dict):
            if "@graph" in data and isinstance(data["@graph"], list):
                for n in data["@graph"]:
                    if isinstance(n, dict) and n.get("@type"):
                        t = n["@type"]
                        types.append(t if isinstance(t, str) else ",".join(map(str, t)))
            elif data.get("@type"):
                t = data["@type"]
                types.append(t if isinstance(t, str) else ",".join(map(str, t)))
        elif isinstance(data, list):
            for n in data:
                if isinstance(n, dict) and n.get("@type"):
                    t = n["@type"]
                    types.append(t if isinstance(t, str) else ",".join(map(str, t)))
    return valid, bad, types

def fetch(u):
    try:
        r = requests.get(u, timeout=30, allow_redirects=True, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
        html = r.text
        soup = BeautifulSoup(html, "html.parser")
        title = clean(soup.title.get_text() if soup.title else "")
        meta = ""
        m = soup.find("meta", attrs={"name": re.compile("^description$", re.I)})
        if m and m.get("content"):
            meta = clean(m.get("content"))
        h1s = [clean(h.get_text()) for h in soup.find_all("h1")]
        h1 = h1s[0] if h1s else ""
        valid, bad, types = ld_types(html)
        # homepage reference for soft404 detection
        sig = (title.lower(), h1.lower(), meta.lower(), tuple(sorted(types)))
        return {
            "path": urlparse(u).path or "/",
            "url": r.url,
            "http": str(r.status_code),
            "final_url": r.url,
            "redirected": r.url != u,
            "title": title,
            "h1": h1,
            "h1_count": len(h1s),
            "meta": meta,
            "meta_len": len(meta),
            "ld_valid": valid,
            "ld_bad": bad,
            "ld_types": types,
            "schema": f"{valid}/{valid + bad} valid" + (f"; {', '.join(types)}" if types else ""),
            "sig": sig,
            "bytes": len(html),
            "error": "",
        }
    except Exception as e:
        return {"path": urlparse(u).path or "/", "url": u, "http": "ERR", "final_url": u,
                "redirected": False, "title": "", "h1": "", "h1_count": 0, "meta": "", "meta_len": 0,
                "ld_valid": 0, "ld_bad": 0, "ld_types": [], "schema": "", "sig": ("", "", "", ()),
                "bytes": 0, "error": f"{type(e).__name__}: {e}"}

results = {}
t0 = time.time()
with ThreadPoolExecutor(max_workers=24) as ex:
    futs = {ex.submit(fetch, u): u for u in urls}
    for i, f in enumerate(as_completed(futs), 1):
        r = f.result()
        results[r["path"]] = r
        if i % 100 == 0:
            print(f"{i}/{len(urls)} {time.time()-t0:.0f}s", file=sys.stderr)

# homepage signature from canonical home
home = results.get("/", results.get("/index.html"))
home_sig = home["sig"] if home else None

out = []
for path in sorted(results, key=lambda p: (p not in ("/", "/index.html"), p)):
    r = results[path]
    issues = []
    if r["http"] != "200":
        issues.append(f"HTTP {r['http']}")
    if r["error"]:
        issues.append(r["error"])
    if not r["title"]:
        issues.append("no title")
    if not r["meta"]:
        issues.append("no meta description")
    if r["h1_count"] == 0:
        issues.append("no H1")
    elif r["h1_count"] > 1:
        issues.append(f"{r['h1_count']} H1s")
    if r["ld_valid"] == 0:
        issues.append("no valid JSON-LD")
    if r["ld_bad"]:
        issues.append(f"{r['ld_bad']} invalid JSON-LD block(s)")
    if home_sig and r["sig"] == home_sig and path not in ("/", "/index.html"):
        issues.append("soft 404 (homepage body)")
    # status label
    if issues:
        status = "; ".join(issues)
    else:
        status = "OK"
    r["issues"] = issues
    r["status"] = status
    out.append(r)

out.sort(key=lambda r: (r["status"] == "OK", r["path"]))

with open("_audit_5cd66aa1_now.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["path", "url", "final_url", "redirected", "http", "title", "h1", "h1_count",
                                     "meta", "meta_len", "ld_valid", "ld_bad", "ld_types", "schema", "status", "issues", "bytes", "error"])
    w.writeheader()
    for r in out:
        rr = {k: v for k, v in r.items() if k != "sig"}
        rr["ld_types"] = ", ".join(r["ld_types"])
        w.writerow(rr)

print("TOTAL", len(out))
from collections import Counter
print("http:", Counter(r["http"] for r in out))
print("status:", Counter(r["status"] for r in out))
print("redirects:", sum(1 for r in out if r["redirected"]))
print("errors:", sum(1 for r in out if r["error"]))
print("elapsed", round(time.time() - t0, 1))
print("\nPROBLEMS:")
for r in out:
    if r["status"] != "OK":
        print(f"{r['path']:<70} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")
