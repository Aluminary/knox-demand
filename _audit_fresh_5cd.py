import csv, json, os, re, time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = "."
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
HDRS = {"User-Agent": UA, "Accept": "text/html,application/json;q=0.9,*/*;q=0.8"}
EXTRA = ["/about", "/browse", "/glossary", "/page08-electrical",
         "/page500-story-home-journey", "/page501-story-home-fixes-planting",
         "/privacy", "/search"]


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def page_path(slug):
    if slug in ("index.html", ""):
        return "/"
    return "/" + (slug[:-5] if slug.endswith(".html") else slug)


def parse(html, url):
    soup = BeautifulSoup(html, "html.parser")
    title = clean(soup.title.get_text() if soup.title else "")
    metas = []
    for m in soup.find_all("meta", attrs={"name": re.compile("^description$", re.I)}):
        c = m.get("content")
        if c:
            metas.append(clean(c))
    meta = metas[0] if metas else ""
    h1s = [clean(h.get_text(" ", strip=True)) for h in soup.find_all("h1")]
    ld_blocks = soup.find_all("script", attrs={"type": re.compile("ld\\+json", re.I)})
    ld_valid = ld_bad = 0
    types = []
    bad_urls = []
    for b in ld_blocks:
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
        nodes = data.get("@graph") if isinstance(data, dict) and isinstance(data.get("@graph"), list) else ([data] if isinstance(data, dict) else data)
        if isinstance(nodes, dict):
            nodes = [nodes]
        for n in nodes if isinstance(nodes, list) else []:
            if not isinstance(n, dict):
                continue
            t = n.get("@type")
            if t:
                types.append(t if isinstance(t, str) else ",".join(map(str, t)))
            s = json.dumps(n, ensure_ascii=False)
            if "https://https://" in s or "knox-demand.pages.dev.knox-demand.pages.dev" in s:
                bad_urls.append("malformed host")
    return {
        "title": title, "title_len": len(title), "meta": meta, "meta_len": len(meta),
        "meta_count": len(metas), "h1s": h1s, "h1_count": len(h1s),
        "h1": h1s[0] if h1s else "", "h1_text_all": " | ".join(h1s),
        "ld_valid": ld_valid, "ld_bad": ld_bad, "ld_types": list(dict.fromkeys(types)),
        "ld_bad_urls": len(set(bad_urls)),
        "canonical": clean(soup.find("link", attrs={"rel": re.compile("^canonical$", re.I)}).get("href")) if soup.find("link", attrs={"rel": re.compile("^canonical$", re.I)}) else "",
    }


def norm_text(html):
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    return re.sub(r"\s+", " ", soup.get_text(" ", strip=True)).lower()


def fetch(path):
    url = BASE + path
    try:
        r = requests.get(url, timeout=25, allow_redirects=True, headers=HDRS)
        html = r.text
        p = parse(html, r.url)
        p.update({
            "path": path, "url": r.url, "http": str(r.status_code),
            "final_url": r.url, "redirected": r.url != url,
            "bytes": len(html), "x_robots": r.headers.get("x-robots-tag", ""),
            "content_type": r.headers.get("content-type", ""),
            "sig": hash(norm_text(html)) & 0xFFFFFFFF,
            "error": "",
        })
        return p
    except Exception as e:
        return {"path": path, "url": url, "http": "ERR", "final_url": url, "redirected": False,
                "bytes": 0, "x_robots": "", "content_type": "", "sig": 0, "error": f"{type(e).__name__}: {e}",
                "title": "", "title_len": 0, "meta": "", "meta_len": 0, "meta_count": 0,
                "h1s": [], "h1_count": 0, "h1": "", "h1_text_all": "", "ld_valid": 0, "ld_bad": 0,
                "ld_types": [], "ld_bad_urls": 0, "canonical": ""}


def main():
    t0 = time.time()
    si = requests.get(BASE + "/search-index.json", timeout=60, headers=HDRS).json()["pages"]
    si_slugs = [p["slug"] for p in si]
    si_map = {p["slug"]: p for p in si}
    print("SI entries:", len(si), "unique:", len(set(si_slugs)), flush=True)

    paths = []
    for s in si_slugs:
        p = page_path(s)
        if p not in paths:
            paths.append(p)
    for e in EXTRA:
        if e not in paths:
            paths.append(e)
    # ensure homepage
    if "/" not in paths:
        paths.append("/")
    print("Auditing", len(paths), "URLs", flush=True)

    results = {}
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(fetch, p): p for p in paths}
        for i, f in enumerate(as_completed(futs), 1):
            r = f.result()
            results[r["path"]] = r
            if i % 100 == 0:
                print(f"  {i}/{len(paths)} {time.time()-t0:.0f}s", flush=True)

    home = results.get("/") or results.get("/index.html")
    home_sig = home["sig"] if home else None
    home_title = clean(home["title"]) if home else ""

    out = []
    for path in sorted(results, key=lambda p: (p not in ("/", "/index.html"), p)):
        r = results[path]
        issues = []
        if r["http"] != "200":
            issues.append(f"HTTP {r['http']}")
        if r["error"]:
            issues.append(r["error"])
        if r["redirected"] and not path.endswith(".html"):
            issues.append("redirect")
        if not r["title"]:
            issues.append("no title")
        elif r["title_len"] > 60:
            issues.append(f"title {r['title_len']}>60")
        if not r["meta"]:
            issues.append("no meta description")
        elif r["meta_len"] > 160:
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
        if r["ld_bad_urls"]:
            issues.append(f"{r['ld_bad_urls']} malformed JSON-LD host")
        if home_sig is not None and r["sig"] == home_sig and path not in ("/", "/index.html"):
            issues.append("soft 404 (homepage body)")
        # compare to search index
        slug = None
        for s, p in si_map.items():
            if page_path(s) == path:
                slug = s
                break
        if slug:
            exp = clean(si_map[slug].get("title", ""))
            if exp and r["title"] and r["title"] != exp:
                issues.append("title differs from search-index")
        else:
            issues.append("not in search-index")
        if r["x_robots"]:
            pass
        r["issues"] = issues
        r["status"] = "; ".join(issues) if issues else "OK"
        r["slug"] = slug or ""
        out.append(r)

    out.sort(key=lambda r: (r["status"] != "OK", r["path"]))
    ok = sum(1 for r in out if r["status"] == "OK")
    print(f"\nSUMMARY URLs={len(out)} OK={ok} ISSUES={len(out)-ok} elapsed={time.time()-t0:.0f}s")
    print("HTTP:", {k: sum(1 for r in out if r["http"] == k) for k in sorted({r["http"] for r in out})})
    print("NOINDEX:", sum(1 for r in out if "noindex" in r["x_robots"].lower()))

    cols = ["path", "url", "http", "title", "title_len", "meta", "meta_len", "meta_count",
            "h1", "h1_count", "ld_valid", "ld_bad", "ld_types", "canonical", "x_robots",
            "status", "issues", "slug"]
    with open("_audit_5cd66aa1_fresh_20261206.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            row = {k: r.get(k, "") for k in cols}
            row["ld_types"] = "; ".join(r.get("ld_types", []))
            w.writerow(row)

    print("\nPROBLEMS")
    for r in out:
        if r["status"] != "OK":
            print(f"{r['path']:<50} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")

    with open("_audit_5cd66aa1_fresh_20261206.md", "w", encoding="utf-8") as f:
        f.write("# Knox Demand 5cd66aa1 fresh audit 2026-12-06\n\n")
        f.write(f"URLs {len(out)} OK {ok} issues {len(out)-ok}\n\n")
        f.write("| Page | HTTP | Title | H1 | Meta | Schema | Status |\n|---|---|---|---|---|---|---|\n")
        for r in out:
            if r["status"] == "OK":
                continue
            schema = f"{r['ld_valid']} valid" + (f", {', '.join(r['ld_types'])}" if r["ld_types"] else "")
            f.write(f"| {r['path']} | {r['http']} | {r['title']} | {r['h1_count']}: {r['h1']} | "
                    f"{r['meta_len']} chars | {schema} | {r['status']} |\n")


if __name__ == "__main__":
    main()