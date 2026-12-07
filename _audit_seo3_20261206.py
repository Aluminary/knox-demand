import csv, json, os, re, time, hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed
from bs4 import BeautifulSoup
import requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:/Users/Nathans first comput/knox"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
HDRS = {"User-Agent": UA}

def clean(s):
    return re.sub(r"\s+", " ", (s or "")).strip()

def analyze(html):
    soup = BeautifulSoup(html, "html.parser")
    title = clean(soup.title.get_text() if soup.title else "")
    h1s = [clean(h.get_text(" ", strip=True)) for h in soup.find_all("h1")]

    # valid meta description tags
    meta_tags = []
    for m in re.finditer(r"<meta\b[^>]*>", html, re.I | re.S):
        tag = m.group(0)
        if re.search(r'name\s*=\s*["\']description["\']', tag, re.I):
            cm = re.search(r'content\s*=\s*["\'](.*?)["\']', tag, re.I | re.S)
            meta_tags.append((m.start(), m.end(), clean(cm.group(1)) if cm else ""))
    valid_meta = [t for _, _, t in meta_tags if t]
    # malformed: description attribute outside a meta tag
    malformed = 0
    malformed_text = []
    for m in re.finditer(r'name\s*=\s*["\']description["\']', html, re.I):
        in_tag = any(s <= m.start() < e for s, e, _ in meta_tags)
        if not in_tag:
            malformed += 1
            window = html[max(0, m.start() - 80):m.start() + 400]
            cm = re.search(r'content\s*=\s*["\'](.*?)["\']', window, re.I | re.S)
            malformed_text.append(clean(cm.group(1)) if cm else "")
    meta_text = valid_meta[0] if valid_meta else (malformed_text[0] if malformed_text else "")

    blocks = soup.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()})
    ld_valid = ld_bad = 0
    types = []
    bad_host = 0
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
        if isinstance(data, dict) and isinstance(data.get("@graph"), list):
            nodes = data["@graph"]
        elif isinstance(data, list):
            nodes = data
        else:
            nodes = [data]
        for n in nodes:
            if isinstance(n, dict):
                t = n.get("@type")
                if t:
                    types.append(t if isinstance(t, str) else ",".join(map(str, t)))
        bad_host += raw.count("https://https://") + raw.count("pages.dev.pages.dev")

    return {
        "title": title, "meta_count": len(valid_meta), "meta": meta_text,
        "meta_status": "valid" if valid_meta else ("malformed" if malformed else "missing"),
        "malformed_meta": malformed, "h1s": h1s, "h1": h1s[0] if h1s else "", "h1_count": len(h1s),
        "ld_valid": ld_valid, "ld_bad": ld_bad, "ld_types": types,
        "schema": f"{ld_valid}/{ld_valid+ld_bad} valid" + (f"; {', '.join(dict.fromkeys(types))}" if types else ""),
        "bad_host": bad_host,
    }

def fetch(path):
    url = BASE + path
    try:
        r = requests.get(url, timeout=30, allow_redirects=True, headers=HDRS)
        html = r.text
        sig = hashlib.md5(re.sub(r"\s+", " ", html).encode()).hexdigest()[:16]
        a = analyze(html)
        return {"path": path, "url": r.url, "http": str(r.status_code), "final_url": r.url,
                "redirected": r.url != url, "bytes": len(html), "sig": sig, "error": "", **a}
    except Exception as e:
        return {"path": path, "url": url, "http": "ERR", "final_url": url, "redirected": False,
                "bytes": 0, "sig": "", "error": f"{type(e).__name__}: {e}",
                "title": "", "meta_count": 0, "meta": "", "meta_status": "missing", "malformed_meta": 0,
                "h1s": [], "h1": "", "h1_count": 0, "ld_valid": 0, "ld_bad": 0, "ld_types": [],
                "schema": "", "bad_host": 0}

def slug_to_path(slug):
    if slug in ("index.html", "index", ""):
        return "/"
    return "/" + slug[:-5] + ".html" if slug.endswith(".html") else "/" + slug + ".html"

def main():
    t0 = time.time()
    si = requests.get(BASE + "/search-index.json", timeout=60, headers=HDRS).json()
    pages = si.get("pages", si) if isinstance(si, dict) else si
    si_slugs = [p["slug"] for p in pages]
    si_by_slug = {p["slug"]: p for p in pages}
    print("SI pages:", len(si_slugs), "unique:", len(set(si_slugs)), flush=True)

    content_dir = os.path.join(ROOT, "content")
    local = sorted(f for f in os.listdir(content_dir)
                   if f.endswith(".html") and not f.startswith(("dummy", "live_")))
    print("local html:", len(local), flush=True)

    candidates = set(local) | set(si_slugs)
    paths = [slug_to_path(s) for s in sorted(candidates)]
    print("unique URLs:", len(paths), flush=True)

    results = {}
    with ThreadPoolExecutor(max_workers=32) as ex:
        futs = {ex.submit(fetch, p): p for p in paths}
        for i, f in enumerate(as_completed(futs), 1):
            r = f.result()
            results[r["path"]] = r
            if i % 200 == 0:
                print(f"  {i}/{len(paths)}", flush=True)

    home = results.get("/") or results.get("/index.html")
    home_sig = home["sig"] if home else ""
    home_title = home["title"] if home else ""

    out = []
    for path in paths:
        r = results.get(path)
        if r is None:
            r = {"path": path, "http": "MISSING", "title": "", "meta_count": 0, "meta": "",
                 "meta_status": "missing", "malformed_meta": 0, "h1_count": 0, "h1": "",
                 "ld_valid": 0, "ld_bad": 0, "schema": "", "bad_host": 0, "sig": "", "url": BASE + path}
        issues = []
        if r["http"] != "200":
            issues.append(f"HTTP {r['http']}")
        if r["error"]:
            issues.append(r["error"])
        if not r["title"]:
            issues.append("no title")
        elif len(r["title"]) > 60:
            issues.append(f"title {len(r['title'])}>60")
        if r["meta_count"] == 0:
            issues.append("no valid meta description" + (f" (malformed tag x{r['malformed_meta']})" if r["malformed_meta"] else ""))
        elif len(r["meta"]) > 160:
            issues.append(f"meta {len(r['meta'])}>160")
        if r["h1_count"] == 0:
            issues.append("no H1")
        elif r["h1_count"] > 1:
            issues.append(f"{r['h1_count']} H1s")
        if r["ld_valid"] == 0:
            issues.append("no valid JSON-LD")
        if r["ld_bad"]:
            issues.append(f"{r['ld_bad']} invalid JSON-LD block(s)")
        if r["bad_host"]:
            issues.append(f"malformed JSON-LD host x{r['bad_host']}")
        if home_sig and r["sig"] == home_sig and path not in ("/", "/index.html"):
            issues.append("homepage body (soft 404)")
        slug = "index.html" if path in ("/", "/index.html") else path.lstrip("/")
        in_si = slug in si_by_slug
        if slug not in ("index.html", "search.html") and not in_si:
            issues.append("missing from search-index.json")
        if in_si:
            exp = si_by_slug[slug].get("title", "")
            if exp and r["title"] and r["title"] != exp and r["sig"] != home_sig:
                issues.append("title differs from search-index")
        r["issues"] = issues
        r["status"] = "; ".join(issues) if issues else "OK"
        r["in_si"] = in_si
        out.append(r)

    out.sort(key=lambda r: (r["status"] != "OK", r["path"]))
    ok = sum(1 for r in out if r["status"] == "OK")
    print("\nSUMMARY")
    print("URLs:", len(out), "OK:", ok, "issues:", len(out) - ok)
    print("HTTP:", {k: sum(1 for r in out if r["http"] == k) for k in sorted({r["http"] for r in out}, key=str)})
    print("elapsed:", round(time.time() - t0, 1))

    cols = ["path", "url", "http", "title", "meta", "meta_status", "h1", "h1_count",
            "ld_valid", "ld_bad", "schema", "bad_host", "in_si", "status"]
    with open("_audit_5cd66aa1_20261206_full.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            w.writerow({k: r.get(k, "") for k in cols})

    print("\nPROBLEMS", sum(1 for r in out if r["status"] != "OK"))
    for r in out:
        if r["status"] != "OK":
            print(f"{r['path']:<50} {r['http']:>3} | H1:{r['h1_count']} | {r['status']}")

    missing_si = [s for s in sorted(local) if s not in si_by_slug]
    extra_si = [s for s in sorted(si_slugs) if s not in set(local)]
    print("\ncontent pages:", len(local), "missing from SI:", len(missing_si))
    print("missing:", json.dumps(missing_si))
    print("SI not in content:", len(extra_si), extra_si[:20])

if __name__ == "__main__":
    main()
