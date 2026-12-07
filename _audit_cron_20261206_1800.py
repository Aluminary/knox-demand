import csv, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
HDRS = {"User-Agent": UA, "Accept": "text/html,application/json;q=0.9,*/*;q=0.8"}


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def page_path(slug):
    if slug in ("index.html", ""):
        return "/"
    return "/" + (slug[:-5] if slug.endswith(".html") else slug)


def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    title = clean(soup.title.get_text() if soup.title else "")
    metas = []
    for m in soup.find_all("meta", attrs={"name": re.compile("^description$", re.I)}):
        c = m.get("content")
        if c:
            metas.append(clean(c))
    meta = metas[0] if metas else ""
    h1s = [clean(h.get_text(" ", strip=True)) for h in soup.find_all("h1")]
    ld_blocks = soup.find_all("script", attrs={"type": re.compile(r"ld\+json", re.I)})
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
        if isinstance(data, dict) and isinstance(data.get("@graph"), list):
            nodes = data["@graph"]
        elif isinstance(data, dict):
            nodes = [data]
        else:
            nodes = data if isinstance(data, list) else []
        for n in nodes:
            if not isinstance(n, dict):
                continue
            t = n.get("@type")
            if t:
                types.append(t if isinstance(t, str) else ",".join(map(str, t)))
            s = json.dumps(n, ensure_ascii=False)
            if "https://https://" in s or "pages.dev.knox-demand.pages.dev" in s:
                bad_urls.append("malformed host")
    canon = soup.find("link", attrs={"rel": re.compile("^canonical$", re.I)})
    return {
        "title": title,
        "title_len": len(title),
        "meta": meta,
        "meta_len": len(meta),
        "meta_count": len(metas),
        "h1s": h1s,
        "h1_count": len(h1s),
        "h1": h1s[0] if h1s else "",
        "ld_valid": ld_valid,
        "ld_bad": ld_bad,
        "ld_types": list(dict.fromkeys(types)),
        "ld_bad_urls": len(set(bad_urls)),
        "canonical": clean(canon.get("href")) if canon else "",
        "x_robots": clean((soup.find("meta", attrs={"name": re.compile("robots", re.I)}) or {}).get("content")) if soup.find("meta", attrs={"name": re.compile("robots", re.I)}) else "",
    }


def fetch(path):
    try:
        r = requests.get(BASE + path, headers=HDRS, timeout=30, allow_redirects=True)
        if r.status_code != 200 or "text/html" not in r.headers.get("content-type", "").lower():
            # try to still parse
            pass
        d = parse(r.text)
        d["path"] = path
        d["url"] = r.url
        d["http"] = str(r.status_code)
        d["redirected"] = r.history != []
        d["content_type"] = r.headers.get("content-type", "")
        d["sig"] = clean(BeautifulSoup(r.text, "html.parser").get_text(" ", strip=True))[:300]
        return d
    except Exception as e:
        return {"http": "ERR", "error": str(e)[:80], "title": "", "meta": "", "h1": "", "h1_count": 0,
                "ld_valid": 0, "ld_bad": 0, "ld_types": [], "meta_count": 0, "title_len": 0, "meta_len": 0,
                "path": path, "url": BASE + path, "redirected": False, "x_robots": "", "canonical": "",
                "sig": "", "content_type": ""}


def main():
    t0 = time.time()
    si = requests.get(BASE + "/search-index.json", headers=HDRS, timeout=60).json()["pages"]
    si_slugs = [p["slug"] for p in si]
    si_map = {p["slug"]: p for p in si}
    print("SI entries:", len(si), "unique:", len(set(si_slugs)), flush=True)

    paths = []
    for s in si_slugs:
        p = page_path(s)
        if p not in paths:
            paths.append(p)
    # also test every HTML slug present locally (so deleted/unindexed files show up)
    # add every slug that exists in content/ so unindexed or stale files surface as 404s
    for f in sorted(os.listdir("content")):
        if f.endswith(".html"):
            p = page_path(f)
            if p not in paths:
                paths.append(p)
    print("Auditing", len(paths), "URLs", flush=True)

    results = {}
    with ThreadPoolExecutor(max_workers=20) as ex:
        futs = {ex.submit(fetch, p): p for p in paths}
        for i, f in enumerate(as_completed(futs), 1):
            results[futs[f]] = f.result()
            if i % 100 == 0:
                print(f"  {i}/{len(paths)} {time.time()-t0:.0f}s", flush=True)

    home = results.get("/")
    home_sig = home["sig"] if home else None
    out = []
    for path in sorted(results, key=lambda p: (p not in ("/", "/index.html"), p)):
        r = results[path]
        issues = []
        if r.get("http") != "200":
            issues.append(f"HTTP {r.get('http')}")
        if r.get("error"):
            issues.append(r["error"])
        if r.get("redirected"):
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
        if home_sig and r["sig"] and path not in ("/", "/index.html") and r["sig"] == home_sig:
            issues.append("soft 404 (homepage body)")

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
        if "noindex" in r.get("x_robots", "").lower():
            issues.append("noindex")
        if r["canonical"] and not r["canonical"].startswith("https://"):
            issues.append("bad canonical")
        r["issues"] = issues
        r["status"] = "; ".join(issues) if issues else "OK"
        r["slug"] = slug or ""
        out.append(r)

    out.sort(key=lambda r: (r.get("status") != "OK", r.get("path") or r.get("url", "")))
    ok = sum(1 for r in out if r["status"] == "OK")
    print(f"\nSUMMARY URLs={len(out)} OK={ok} ISSUES={len(out)-ok} elapsed={time.time()-t0:.0f}s")
    print("HTTP:", {k: sum(1 for r in out if r["http"] == k) for k in sorted({r["http"] for r in out}, key=str)})
    print("NOINDEX:", sum(1 for r in out if "noindex" in r.get("x_robots", "").lower()))
    print("NO SI:", sum(1 for r in out if "not in search-index" in r["status"]))

    cols = ["path", "url", "http", "title", "title_len", "meta", "meta_len", "meta_count",
            "h1", "h1_count", "ld_valid", "ld_bad", "ld_types", "canonical", "x_robots",
            "status", "issues", "slug"]
    with open("_audit_5cd66aa1_20261206_final.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            row = {k: r.get(k, "") for k in cols}
            row["ld_types"] = "; ".join(r.get("ld_types", []))
            w.writerow(row)

    print("\nPROBLEMS")
    for r in out:
        if r["status"] != "OK":
            print(f"{r['path']:<52} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")


if __name__ == "__main__":
    main()