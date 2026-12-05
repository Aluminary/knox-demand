import csv, json, os, re, time, hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:/Users/Nathans first comput/knox"
os.chdir(ROOT)

SCRATCH = {"dummy_check.html", "live_home.html", "live_p01.html", "live_p03.html",
           "live_p19.html", "live_page01.html"}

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

def fetch(u):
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
        # body signature for soft-404 detection
        sig = hashlib.md5(re.sub(r"\s+", " ", html).encode()).hexdigest()[:16]
        return {
            "path": urlparse(u).path, "url": r.url, "http": str(r.status_code),
            "final_url": r.url, "redirected": r.url != u,
            "title": title, "meta": meta, "meta_len": len(meta),
            "meta_count": len(metas), "h1s": h1s, "h1": h1s[0] if h1s else "",
            "h1_count": len(h1s), "ld_valid": valid, "ld_bad": bad,
            "ld_types": types, "schema": f"{valid}/{valid+bad} valid" + (f"; {', '.join(dict.fromkeys(types))}" if types else ""),
            "sig": sig, "bytes": len(html), "error": "",
        }
    except Exception as e:
        return {"path": urlparse(u).path, "url": u, "http": "ERR", "final_url": u,
                "redirected": False, "title": "", "meta": "", "meta_len": 0, "meta_count": 0,
                "h1s": [], "h1": "", "h1_count": 0, "ld_valid": 0, "ld_bad": 0, "ld_types": [],
                "schema": "", "sig": "", "bytes": 0, "error": f"{type(e).__name__}: {e}"}

# --- page list from live search-index (authoritative), plus /search.html ---
si = json.load(open("search-index.json", encoding="utf-8-sig"))
pages = si["pages"] if isinstance(si, dict) else si
slugs = [p["slug"] for p in pages]
print("search-index pages:", len(slugs), "unique:", len(set(slugs)))

paths = []
for s in slugs:
    # canonical extensionless URL
    path = "/" + s[:-5] if s.endswith(".html") else "/" + s
    if path not in paths:
        paths.append(path)
if "/search.html" not in paths:
    paths.append("/search.html")
if "/" not in paths:
    paths.insert(0, "/")

print("auditing", len(paths), "URLs")
t0 = time.time()
results = {}
with ThreadPoolExecutor(max_workers=32) as ex:
    futs = {ex.submit(fetch, BASE + p): p for p in paths}
    for i, f in enumerate(as_completed(futs), 1):
        r = f.result()
        results[r["path"]] = r
        if i % 100 == 0:
            print(f"  {i}/{len(paths)} {time.time()-t0:.0f}s", flush=True)

# homepage signature
home = results.get("/") or results.get("/index.html")
home_sig = home["sig"] if home else None

# real content pages not in search-index
content = sorted(os.path.basename(p) for p in __import__("glob").glob("content/*.html"))
scratch = set(SCRATCH)
extra_content = [c for c in content if c not in set(slugs) and c not in scratch]
missing_si = sorted(c for c in content if c not in set(slugs) and c not in scratch)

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

# --- search-index sync ---
si_set = set(slugs)
csv_set = set(results.keys())
si_missing_pages = [s for s in slugs if ("/" + s[:-5] if s.endswith(".html") else "/" + s) not in csv_set]
content_in_si = [c for c in content if c in si_set and c not in scratch]
content_extra = [c for c in content if c not in si_set and c not in scratch]

print("\nSUMMARY")
print("URLs:", len(out))
print("HTTP:", {k: sum(1 for r in out if r["http"] == k) for k in sorted({r["http"] for r in out})})
print("OK:", sum(1 for r in out if r["status"] == "OK"))
print("non-OK:", sum(1 for r in out if r["status"] != "OK"))
print("redirects (.html -> slug):", sum(1 for r in out if r["redirected"]))
print("search-index:", len(slugs), "unique", len(si_set))
print("content html:", len(content), "real (non-scratch):", len(content_in_si) + len(content_extra))
print("content missing from SI:", content_extra)
print("SI pages not audited:", si_missing_pages)
print("elapsed:", round(time.time() - t0, 1))

with open("_audit_5cd66aa1_fresh.csv", "w", newline="", encoding="utf-8-sig") as f:
    cols = ["path", "url", "final_url", "redirected", "http", "title", "h1", "h1_count", "meta",
            "meta_len", "ld_valid", "ld_bad", "schema", "status", "bytes"]
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    for r in out:
        w.writerow(r)

print("\nPROBLEMS")
for r in out:
    if r["status"] != "OK":
        print(f"{r['path']:<55} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")

with open("_audit5cd_summary.txt", "w", encoding="utf-8") as f:
    f.write(f"URLs {len(out)} OK {sum(1 for r in out if r['status']=='OK')} issues {sum(1 for r in out if r['status']!='OK')}\n")
    f.write("SI " + str(len(slugs)) + " content " + str(len(content)) + " extra " + str(content_extra) + "\n")
