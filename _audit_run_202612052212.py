import csv, json, os, re, time, hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:/Users/Nathans first comput/knox"
os.chdir(ROOT)

def clean(s):
    return re.sub(r"\s+", " ", (s or "")).strip()

def ld_info(html):
    soup = BeautifulSoup(html, "html.parser")
    blocks = soup.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()})
    valid = bad = 0
    types = []
    for b in blocks:
        raw = (b.string or b.get_text() or "").strip()
        if not raw:
            bad += 1
            continue
        try:
            data = json.loads(raw)
        except Exception:
            bad += 1
            continue
        valid += 1
        nodes = []
        if isinstance(data, dict):
            if isinstance(data.get("@graph"), list):
                nodes = data["@graph"]
            else:
                nodes = [data]
        elif isinstance(data, list):
            nodes = data
        for n in nodes:
            if isinstance(n, dict) and n.get("@type"):
                t = n["@type"]
                types.append(t if isinstance(t, str) else ",".join(map(str, t)))
    return valid, bad, types

def fetch(path):
    u = BASE + path
    try:
        r = requests.get(u, timeout=30, allow_redirects=True,
                         headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
        html = r.text
        soup = BeautifulSoup(html, "html.parser")
        title = clean(soup.title.get_text() if soup.title else "")
        metas = soup.find_all("meta", attrs={"name": re.compile("^description$", re.I)})
        meta = clean(metas[0].get("content")) if metas and metas[0].get("content") else ""
        h1s = [clean(h.get_text(" ", strip=True)) for h in soup.find_all("h1")]
        valid, bad, types = ld_info(html)
        sig = hashlib.md5(re.sub(r"\s+", " ", html).encode()).hexdigest()[:16]
        return {
            "path": path, "url": r.url, "http": str(r.status_code), "final_url": r.url,
            "redirected": r.url != u, "title": title, "title_len": len(title),
            "meta": meta, "meta_len": len(meta), "meta_count": len(metas),
            "h1s": h1s, "h1": h1s[0] if h1s else "", "h1_count": len(h1s),
            "ld_valid": valid, "ld_bad": bad, "ld_types": types,
            "schema": f"{valid}/{valid+bad} valid" + (f"; {', '.join(dict.fromkeys(types))}" if types else ""),
            "sig": sig, "bytes": len(html), "error": "",
        }
    except Exception as e:
        return {"path": path, "url": u, "http": "ERR", "final_url": u, "redirected": False,
                "title": "", "title_len": 0, "meta": "", "meta_len": 0, "meta_count": 0,
                "h1s": [], "h1": "", "h1_count": 0, "ld_valid": 0, "ld_bad": 0, "ld_types": [],
                "schema": "", "sig": "", "bytes": 0, "error": f"{type(e).__name__}: {e}"}

# authoritative page list: live search-index
live = requests.get(BASE + "/search-index.json", timeout=60, headers={"User-Agent": "Mozilla/5.0"}).json()
pages = live["pages"] if isinstance(live, dict) else live
slugs = [p["slug"] for p in pages]
print("live SI pages:", len(slugs), "unique:", len(set(slugs)))

paths = []
for s in slugs:
    path = "/" + s[:-5] if s.endswith(".html") else "/" + s
    if path not in paths:
        paths.append(path)
if "/" not in paths:
    paths.insert(0, "/")
if "/search.html" not in paths:
    paths.append("/search.html")
print("auditing", len(paths), "URLs (incl /search.html)")

t0 = time.time()
results = {}
with ThreadPoolExecutor(max_workers=32) as ex:
    futs = {ex.submit(fetch, p): p for p in paths}
    for i, f in enumerate(as_completed(futs), 1):
        r = f.result()
        results[r["path"]] = r
        if i % 100 == 0:
            print(f"  {i}/{len(paths)} {time.time()-t0:.0f}s", flush=True)

home = results.get("/") or results.get("/index.html")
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
    if len(r["title"]) > 60:
        issues.append(f"title {r['title_len']}>60")
    if not r["meta"]:
        issues.append("no meta description")
    elif len(r["meta"]) > 160:
        issues.append(f"meta {r['meta_len']}>160")
    if r["meta_count"] > 1:
        issues.append(f"{r['meta_count']} meta descriptions")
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
    r["issues"] = issues
    r["status"] = "; ".join(issues) if issues else "OK"
    out.append(r)

out.sort(key=lambda r: (r["status"] != "OK", r["path"]))

# sync checks
local_content = sorted(f for f in os.listdir("content") if f.endswith(".html"))
scratch = {"dummy_check.html", "live_home.html", "live_p01.html", "live_p03.html",
           "live_p19.html", "live_page01.html"}
content_real = [c for c in local_content if c not in scratch]
missing_si = [c for c in content_real if c not in set(slugs)]
extra_si = [s for s in slugs if s not in set(content_real) and s != "index.html"]

print("\nSUMMARY")
print("URLs:", len(out))
print("HTTP:", {k: sum(1 for r in out if r["http"] == k) for k in sorted({r["http"] for r in out})})
print("OK:", sum(1 for r in out if r["status"] == "OK"))
print("non-OK:", sum(1 for r in out if r["status"] != "OK"))
print("search-index:", len(slugs), "unique", len(set(slugs)))
print("content html:", len(content_real), "missing from SI:", missing_si)
print("SI pages not in content:", extra_si[:20])
print("elapsed:", round(time.time() - t0, 1))

cols = ["path", "url", "final_url", "redirected", "http", "title", "title_len", "h1", "h1_count",
        "meta", "meta_len", "ld_valid", "ld_bad", "schema", "bytes", "status", "issues"]
with open("_audit_5cd66aa1_20261205.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    for r in out:
        row = dict(r)
        row["issues"] = "; ".join(r["issues"])
        w.writerow(row)

print("\nPROBLEMS")
for r in out:
    if r["status"] != "OK":
        print(f"{r['path']:<58} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")

with open("_audit_5cd66aa1_20261205_summary.txt", "w", encoding="utf-8") as f:
    f.write(f"URLs {len(out)} OK {sum(1 for r in out if r['status']=='OK')} issues {sum(1 for r in out if r['status']!='OK')}\n")
    f.write("missing_from_SI " + json.dumps(missing_si) + "\n")
    f.write("extra_SI " + json.dumps(extra_si) + "\n")