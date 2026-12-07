import csv
import json
import os
import re
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from bs4 import BeautifulSoup

BASE = sys.argv[1] if len(sys.argv) > 1 else "https://5cd66aa1.knox-demand.pages.dev"
PREFIX = sys.argv[2] if len(sys.argv) > 2 else "_audit_5cd"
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
    ld_valid = ld_bad = bad_hosts = missing_ctx = 0
    types = []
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
        if isinstance(data, dict) and data.get("@context") not in (None, "https://schema.org"):
            missing_ctx += 1
        if isinstance(data, dict) and isinstance(data.get("@graph"), list):
            nodes = data["@graph"]
        elif isinstance(data, dict):
            nodes = [data]
        elif isinstance(data, list):
            nodes = data
        else:
            nodes = []
        for n in nodes:
            if not isinstance(n, dict):
                continue
            t = n.get("@type")
            if t:
                types.append(t if isinstance(t, str) else ",".join(map(str, t)))
            s = json.dumps(n, ensure_ascii=False)
            if "https://https://" in s or "pages.dev.knox-demand.pages.dev" in s:
                bad_hosts += 1

    canon = soup.find("link", attrs={"rel": re.compile("^canonical$", re.I)})
    xrobots = soup.find("meta", attrs={"name": re.compile("^robots$", re.I)})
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
        "ld_bad_hosts": bad_hosts,
        "ld_missing_ctx": missing_ctx,
        "canonical": clean(canon.get("href")) if canon else "",
        "meta_robots": clean(xrobots.get("content")) if xrobots else "",
        "text": clean(soup.get_text(" ", strip=True)),
    }


def fetch(path, home_text):
    try:
        r = requests.get(BASE + path, headers=HDRS, timeout=30, allow_redirects=True)
        ctype = r.headers.get("content-type", "")
        d = parse(r.text)
        d["path"] = path
        d["http"] = str(r.status_code)
        d["url"] = r.url
        d["redirected"] = bool(r.history)
        d["content_type"] = ctype
        d["x_robots_header"] = r.headers.get("x-robots-tag", "")
        d["text"] = d.pop("text")
        d["soft404"] = bool(home_text) and len(d["text"]) > 500 and (
            d["text"] == home_text or home_text in d["text"]
        )
        return d
    except Exception as e:
        return {
            "http": "ERR", "error": str(e)[:120], "title": "", "meta": "", "h1": "", "h1_count": 0,
            "ld_valid": 0, "ld_bad": 0, "ld_types": [], "meta_count": 0, "title_len": 0, "meta_len": 0,
            "path": path, "url": BASE + path, "redirected": False, "x_robots": "",
            "canonical": "", "meta_robots": "", "x_robots_header": "", "content_type": "", "text": "",
            "soft404": False, "ld_bad_hosts": 0, "ld_missing_ctx": 0,
        }


def main():
    t0 = time.time()
    si = requests.get(BASE + "/search-index.json", headers=HDRS, timeout=60).json()["pages"]
    si_slugs = [p["slug"] for p in si if isinstance(p, dict) and p.get("slug")]
    si_map = {p["slug"]: p for p in si if isinstance(p, dict) and p.get("slug")}
    print("SI entries:", len(si), "unique:", len(si_map), flush=True)

    paths = []
    for s in si_slugs:
        p = page_path(s)
        if p not in paths:
            paths.append(p)
    for f in sorted(os.listdir("content")):
        if f.endswith(".html"):
            p = page_path(f)
            if p not in paths:
                paths.append(p)
    print("Auditing", len(paths), "URLs", flush=True)

    home = fetch("/", "")
    home_text = home.get("text", "")
    print("Home:", home["http"], len(home_text), "chars", flush=True)

    results = {}
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(fetch, p, home_text): p for p in paths}
        for i, f in enumerate(as_completed(futs), 1):
            results[futs[f]] = f.result()
            if i % 100 == 0:
                print(f"  {i}/{len(paths)} {time.time()-t0:.0f}s", flush=True)

    out = []
    for path in sorted(results, key=lambda p: (p not in ("/", "/index.html"), p)):
        r = results[path]
        issues = []
        if r.get("http") != "200":
            issues.append(f"HTTP {r.get('http')}")
        if r.get("error"):
            issues.append("fetch error")
        if r.get("redirected"):
            issues.append("redirect")
        if r.get("content_type") and "text/html" not in r["content_type"].lower():
            issues.append("not HTML")
        if not r["title"]:
            issues.append("no title")
        elif r["title_len"] > 60:
            issues.append(f"title {r['title_len']}>60")
        if not r["meta"]:
            issues.append("no meta")
        elif r["meta_len"] > 160:
            issues.append(f"meta {r['meta_len']}>160")
        if r["meta_count"] > 1:
            issues.append(f"{r['meta_count']} metas")
        if r["h1_count"] == 0:
            issues.append("no H1")
        elif r["h1_count"] > 1:
            issues.append(f"{r['h1_count']} H1s")
        if r["ld_valid"] == 0:
            issues.append("no valid JSON-LD")
        if r["ld_bad"]:
            issues.append(f"{r['ld_bad']} invalid JSON-LD")
        if r["ld_bad_hosts"]:
            issues.append(f"{r['ld_bad_hosts']} malformed host")
        if r["soft404"] and path not in ("/", "/index.html"):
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
        r["slug"] = slug or ""
        r["issues"] = issues
        r["status"] = "; ".join(issues) if issues else "OK"
        out.append(r)

    out.sort(key=lambda r: (r["status"] != "OK", r["path"]))
    ok = sum(1 for r in out if r["status"] == "OK")
    print(f"\nSUMMARY URLs={len(out)} OK={ok} ISSUES={len(out)-ok} elapsed={time.time()-t0:.0f}s")
    print("HTTP:", dict(Counter(r["http"] for r in out)))
    print("NOINDEX:", sum(1 for r in out if "noindex" in r["status"]))
    print("NO SI:", sum(1 for r in out if "not in search-index" in r["status"]))
    print("SOFT404:", sum(1 for r in out if "soft 404" in r["status"]))
    print("TITLE>60:", sum(1 for r in out if r["title_len"] > 60))
    print("TITLE<50:", sum(1 for r in out if 0 < r["title_len"] < 50))
    print("NO META:", sum(1 for r in out if not r["meta"]))
    print("META>160:", sum(1 for r in out if r["meta_len"] > 160))
    print("NO H1:", sum(1 for r in out if r["h1_count"] == 0))
    print("MULTI H1:", sum(1 for r in out if r["h1_count"] > 1))
    print("NO JSON-LD:", sum(1 for r in out if r["ld_valid"] == 0))
    print("BAD JSON-LD:", sum(1 for r in out if r["ld_bad"]))
    print("BAD HOST:", sum(1 for r in out if r["ld_bad_hosts"]))
    print("CANONICAL MISSING:", sum(1 for r in out if not r["canonical"]))

    cols = ["path", "url", "http", "title", "title_len", "meta", "meta_len", "meta_count",
            "h1", "h1_count", "ld_valid", "ld_bad", "ld_types", "ld_bad_hosts", "canonical",
            "x_robots_header", "meta_robots", "status", "issues", "slug"]
    csv_path = f"tmp/audit_{PREFIX}_20261206_2020.csv"
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            row = {k: r.get(k, "") for k in cols}
            row["ld_types"] = "; ".join(r.get("ld_types", []))
            w.writerow(row)
    print("CSV:", csv_path)

    json_path = f"tmp/audit_{PREFIX}_20261206_2020.json"
    slim = []
    for r in out:
        slim.append({k: r.get(k) for k in cols})
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(slim, f, ensure_ascii=False, indent=1)
    print("JSON:", json_path)

    print("\nPROBLEMS")
    for r in out:
        if r["status"] != "OK":
            print(f"{r['path']:<48} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")


if __name__ == "__main__":
    main()