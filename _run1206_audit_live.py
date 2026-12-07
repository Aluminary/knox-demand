import os, re, json, csv, time, hashlib, collections
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://knox-demand.pages.dev"
ROOT = "content"
OUT_CSV = "_audit_live_20261206.csv"
OUT_SUM = "_audit_live_20261206_summary.txt"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
HDR = {"User-Agent": UA}

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def parse_html(html):
    soup_title = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = clean(re.sub(r"<[^>]+>", " ", soup_title.group(1))) if soup_title else ""
    metas = re.findall(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    metas += re.findall(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']', html, re.S | re.I)
    meta = clean(metas[0]) if metas else ""
    meta_count = len([m for m in metas if clean(m)])
    h1s = [clean(re.sub(r"<[^>]+>", " ", x)) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)]
    ld_blocks = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I)
    ld_valid = ld_bad = 0
    types = []
    bad_host = 0
    for b in ld_blocks:
        b = b.strip()
        if not b:
            ld_bad += 1
            continue
        try:
            d = json.loads(b)
            ld_valid += 1
            nodes = d.get("@graph", []) if isinstance(d, dict) and isinstance(d.get("@graph"), list) else [d]
            for n in nodes:
                if isinstance(n, dict) and n.get("@type"):
                    types.append(n["@type"] if isinstance(n["@type"], str) else ",".join(map(str, n["@type"])))
            if "https://https://" in json.dumps(d) or "knox-demand.pages.dev.knox-demand.pages.dev" in json.dumps(d):
                bad_host += 1
        except Exception:
            ld_bad += 1
    return {
        "title": title, "meta": meta, "meta_count": meta_count,
        "h1s": h1s, "h1": h1s[0] if h1s else "", "h1_count": len(h1s),
        "ld_valid": ld_valid, "ld_bad": ld_bad, "ld_types": types, "bad_host": bad_host,
        "schema": (f"{ld_valid} valid" + (f"; {', '.join(dict.fromkeys(types))}" if types else "; no types")) if ld_valid else "none",
    }

def fetch(path):
    url = BASE + path
    try:
        r = requests.get(url, timeout=30, allow_redirects=True, headers=HDR)
        html = r.text
        p = parse_html(html)
        return {"path": path, "url": r.url, "http": str(r.status_code), "bytes": len(html),
                "sig": hashlib.md5(re.sub(r"\s+", " ", html).encode()).hexdigest()[:16], "error": "", **p}
    except Exception as e:
        return {"path": path, "url": url, "http": "ERR", "bytes": 0, "sig": "", "error": f"{type(e).__name__}: {e}",
                "title": "", "meta": "", "meta_count": 0, "h1s": [], "h1": "", "h1_count": 0,
                "ld_valid": 0, "ld_bad": 0, "ld_types": [], "bad_host": 0, "schema": ""}

def main():
    # expected slugs from local content source of truth
    files = sorted(f for f in os.listdir(ROOT) if f.endswith(".html")
                  and not f.startswith(("dummy", "live_", "analyze", "audit")))
    paths = []
    for f in files:
        paths.append("/" if f == "index.html" else "/" + f[:-5])
    # live search index
    si = requests.get(BASE + "/search-index.json", timeout=60, headers=HDR).json()
    pages = si.get("pages", si) if isinstance(si, dict) else si
    si_slugs = [p["slug"] for p in pages]
    si_title = {p["slug"]: p.get("title", "") for p in pages}
    print("SI pages:", len(si_slugs), "unique:", len(set(si_slugs)), "expected:", len(paths))

    missing_si = sorted(set(f for f in files) - set(si_slugs))
    extra_si = sorted(set(si_slugs) - set(files) - {"index.html"})
    print("missing from SI:", missing_si)
    print("extra in SI:", extra_si[:10], "count", len(extra_si))

    t0 = time.time()
    results = {}
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(fetch, p): p for p in paths}
        for i, f in enumerate(as_completed(futs), 1):
            results[futs[f]] = f.result()
            if i % 100 == 0:
                print(f"  {i}/{len(paths)} {time.time()-t0:.0f}s", flush=True)

    home = results.get("/")
    home_sig = home["sig"] if home else ""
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
        elif len(r["title"]) > 60:
            issues.append(f"title {len(r['title'])}>60")
        if not r["meta"]:
            issues.append("no meta")
        elif len(r["meta"]) > 160:
            issues.append(f"meta {len(r['meta'])}>160")
        if r["meta_count"] > 1:
            issues.append(f"{r['meta_count']} metas")
        if r["h1_count"] == 0:
            issues.append("no H1")
        elif r["h1_count"] > 1:
            issues.append(f"{r['h1_count']} H1s")
        if r["ld_valid"] == 0:
            issues.append("no valid JSON-LD")
        if r["ld_bad"]:
            issues.append(f"{r['ld_bad']} invalid LD")
        if r["bad_host"]:
            issues.append("malformed LD host")
        if home_sig and r["sig"] == home_sig and path not in ("/", "/index.html"):
            issues.append("soft 404 (homepage body)")
        slug = "index.html" if path == "/" else path[1:] + ".html"
        if slug in si_title and r["title"] and r["title"] != si_title[slug]:
            issues.append("title != SI")
        r["issues"] = issues
        r["status"] = "; ".join(issues) if issues else "OK"
        out.append(r)

    out.sort(key=lambda r: (r["status"] != "OK", r["path"]))
    ok = sum(1 for r in out if r["status"] == "OK")
    print("\nSUMMARY")
    print("URLs:", len(out), "OK:", ok, "issues:", len(out) - ok)
    print("HTTP:", dict(collections.Counter(r["http"] for r in out)))
    print("elapsed:", round(time.time() - t0, 1))

    cols = ["path", "url", "http", "bytes", "title", "title_len", "meta", "meta_len", "meta_count",
            "h1", "h1_count", "ld_valid", "ld_bad", "ld_types", "schema", "sig", "status", "issues"]
    with open(OUT_CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            row = dict(r)
            row["title_len"] = len(r["title"])
            row["meta_len"] = len(r["meta"])
            row["ld_types"] = ";".join(r["ld_types"])
            row["issues"] = "; ".join(r["issues"])
            w.writerow(row)

    print("\nPROBLEMS")
    for r in out:
        if r["status"] != "OK":
            print(f"{r['path']:<52} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")

    with open(OUT_SUM, "w", encoding="utf-8") as f:
        f.write(f"URLs {len(out)} OK {ok} issues {len(out)-ok}\n")
        f.write("missing_from_SI " + json.dumps(missing_si) + "\n")
        f.write("extra_SI " + json.dumps(extra_si) + "\n")
        f.write("http " + json.dumps(dict(collections.Counter(r["http"] for r in out))) + "\n")

if __name__ == "__main__":
    main()
