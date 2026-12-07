import csv, json, os, re, time, hashlib, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

import requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:/Users/Nathans first comput/knox"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
HDRS = {"User-Agent": UA}

try:
    from bs4 import BeautifulSoup
    HAVE_BS4 = True
except Exception:
    HAVE_BS4 = False

def clean(s):
    return re.sub(r"\s+", " ", (s or "")).strip()

def parse_html(html):
    if HAVE_BS4:
        soup = BeautifulSoup(html, "html.parser")
        title = clean(soup.title.get_text() if soup.title else "")
        metas = soup.find_all("meta", attrs={"name": re.compile("^description$", re.I)})
        meta = clean(metas[0].get("content")) if metas and metas[0].get("content") else ""
        meta_count = len([m for m in metas if m.get("content")])
        h1s = [clean(h.get_text(" ", strip=True)) for h in soup.find_all("h1")]
        blocks = soup.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()})
        ld_valid = ld_bad = 0
        types = []
        bad_urls = []
        for b in blocks:
            raw = (b.string or b.get_text() or "").strip()
            if not raw:
                ld_bad += 1
                continue
            try:
                data = json.loads(raw)
            except Exception:
                ld_bad += 1
                continue
            ld_valid += 1
            nodes = data.get("@graph", []) if isinstance(data, dict) and isinstance(data.get("@graph"), list) else ([data] if isinstance(data, dict) else data)
            if isinstance(nodes, dict):
                nodes = [nodes]
            for n in nodes:
                if not isinstance(n, dict):
                    continue
                t = n.get("@type")
                if t:
                    types.append(t if isinstance(t, str) else ",".join(map(str, t)))
                s = json.dumps(n, ensure_ascii=False)
                if "https://https://" in s or "knox-demand.pages.dev.knox-demand.pages.dev" in s:
                    bad_urls.append("malformed host in JSON-LD")
        return {
            "title": title, "meta": meta, "meta_count": meta_count, "h1s": h1s,
            "h1": h1s[0] if h1s else "", "h1_count": len(h1s),
            "ld_valid": ld_valid, "ld_bad": ld_bad, "ld_types": types,
            "schema": f"{ld_valid}/{ld_valid+ld_bad} valid" + (f"; {', '.join(dict.fromkeys(types))}" if types else ""),
            "bad_schema_url": len(set(bad_urls)) > 0,
        }
    # fallback regex
    def grp(pat, flags=0):
        m = re.search(pat, html, flags | re.S)
        return m.group(1) if m else ""
    title = clean(re.sub(r"<[^>]+>", " ", grp(r"<title>(.*?)</title>", re.I)))
    meta = clean(grp(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', re.I))
    h1s = [clean(re.sub(r"<[^>]+>", " ", x)) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.I | re.S)]
    blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.I | re.S)
    ld_valid = ld_bad = 0
    types = []
    for raw in blocks:
        raw = raw.strip()
        if not raw:
            ld_bad += 1
            continue
        try:
            data = json.loads(raw)
            ld_valid += 1
            nodes = data.get("@graph", []) if isinstance(data, dict) and isinstance(data.get("@graph"), list) else ([data] if isinstance(data, dict) else data)
            for n in nodes if isinstance(nodes, list) else [nodes]:
                if isinstance(n, dict) and n.get("@type"):
                    t = n["@type"]
                    types.append(t if isinstance(t, str) else ",".join(map(str, t)))
        except Exception:
            ld_bad += 1
    return {"title": title, "meta": meta, "meta_count": 1 if meta else 0, "h1s": h1s,
            "h1": h1s[0] if h1s else "", "h1_count": len(h1s),
            "ld_valid": ld_valid, "ld_bad": ld_bad, "ld_types": types,
            "schema": f"{ld_valid}/{ld_valid+ld_bad} valid" + (f"; {', '.join(dict.fromkeys(types))}" if types else ""),
            "bad_schema_url": ("https://https://" in html)}

def fetch(path):
    url = BASE + path
    try:
        r = requests.get(url, timeout=30, allow_redirects=True, headers=HDRS)
        html = r.text
        sig = hashlib.md5(re.sub(r"\s+", " ", html).encode()).hexdigest()[:16]
        p = parse_html(html)
        return {"path": path, "url": r.url, "http": str(r.status_code), "final_url": r.url,
                "redirected": r.url != url, "bytes": len(html), "sig": sig, "error": "", **p}
    except Exception as e:
        return {"path": path, "url": url, "http": "ERR", "final_url": url, "redirected": False,
                "bytes": 0, "sig": "", "error": f"{type(e).__name__}: {e}",
                "title": "", "meta": "", "meta_count": 0, "h1s": [], "h1": "", "h1_count": 0,
                "ld_valid": 0, "ld_bad": 0, "ld_types": [], "schema": "", "bad_schema_url": False}

def main():
    # authoritative list: live search index
    si = requests.get(BASE + "/search-index.json", timeout=60, headers=HDRS).json()
    pages = si.get("pages", si) if isinstance(si, dict) else si
    si_slugs = [p["slug"] for p in pages]
    si_title = {p["slug"]: p.get("title", "") for p in pages}
    print("SI pages:", len(si_slugs), "unique:", len(set(si_slugs)))

    paths = []
    for s in si_slugs:
        path = "/" if s == "index.html" else "/" + (s[:-5] if s.endswith(".html") else s)
        if path not in paths:
            paths.append(path)
    # core pages referenced by the site / present in local build
    for extra in ["/search.html", "/about.html", "/glossary.html", "/browse.html", "/privacy.html",
                  "/page08-electrical.html", "/page500-story-home-journey.html", "/page501-story-home-fixes-planting.html"]:
        if extra not in paths:
            paths.append(extra)
    print("Auditing", len(paths), "URLs")

    t0 = time.time()
    results = {}
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(fetch, p): p for p in paths}
        for i, f in enumerate(as_completed(futs), 1):
            r = f.result()
            results[r["path"]] = r
            if i % 100 == 0:
                print(f"  {i}/{len(paths)} {time.time()-t0:.0f}s", flush=True)

    home = results.get("/") or results.get("/index.html")
    home_sig = home["sig"] if home else ""
    si_by_path = {}
    for p in pages:
        s = p["slug"]
        path = "/" if s == "index.html" else "/" + (s[:-5] if s.endswith(".html") else s)
        si_by_path[path] = p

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
            issues.append("no meta description")
        elif len(r["meta"]) > 160:
            issues.append(f"meta {len(r['meta'])}>160")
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
        if r.get("bad_schema_url"):
            issues.append("malformed JSON-LD URL")
        if home_sig and r["sig"] == home_sig and path not in ("/", "/index.html"):
            issues.append("soft 404 (homepage body)")
        if path in si_by_path:
            exp = si_by_path[path].get("title", "")
            if exp and r["title"] and r["title"] != exp and not r["sig"] == home_sig:
                issues.append("title differs from search-index")
        r["issues"] = issues
        r["status"] = "; ".join(issues) if issues else "OK"
        out.append(r)

    out.sort(key=lambda r: (r["status"] != "OK", r["path"]))
    ok = sum(1 for r in out if r["status"] == "OK")
    print("\nSUMMARY")
    print("URLs:", len(out), "OK:", ok, "issues:", len(out) - ok)
    print("HTTP:", {k: sum(1 for r in out if r["http"] == k) for k in sorted({r["http"] for r in out})})
    print("elapsed:", round(time.time() - t0, 1))

    cols = ["path", "url", "final_url", "redirected", "http", "title", "title_len", "meta",
            "meta_len", "meta_count", "h1", "h1_count", "ld_valid", "ld_bad", "schema",
            "bytes", "status", "issues"]
    with open("_audit_5cd66aa1_20261206.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            row = dict(r)
            row["title_len"] = len(r["title"])
            row["meta_len"] = len(r["meta"])
            row["issues"] = "; ".join(r["issues"])
            w.writerow(row)

    print("\nPROBLEMS")
    for r in out:
        if r["status"] != "OK":
            print(f"{r['path']:<52} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")

    # SI coverage vs live-known core / local content
    local = sorted(f for f in os.listdir(ROOT + "/content") if f.endswith(".html") and not f.startswith(("dummy", "live_")))
    local = [f for f in local if f not in ("about.html", "browse.html", "glossary.html", "privacy.html", "search.html", "index.html")]
    missing_si = sorted(set(local) - set(si_slugs))
    extra_si = sorted(set(si_slugs) - set(local) - {"index.html"})
    print("\ncontent pageNN:", len(local), "missing from SI:", missing_si)
    print("SI not in content:", extra_si[:10])

    with open("_audit_5cd66aa1_20261206_summary.txt", "w", encoding="utf-8") as f:
        f.write(f"URLs {len(out)} OK {ok} issues {len(out)-ok}\n")
        f.write("missing_from_SI " + json.dumps(missing_si) + "\n")
        f.write("extra_SI " + json.dumps(extra_si) + "\n")

if __name__ == "__main__":
    main()