import csv, json, os, re, sys, time, html
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "https://a2d8cfc8.knox-demand.pages.dev"
ROOT = "C:/Users/Nathans first comput/knox"
IN_CSV = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1600.csv")
OUT_CSV = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1634_a2d8cfc8.csv")
OUT_MD = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1634_a2d8cfc8.md")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.I | re.S)
SCRIPT_RE = re.compile(
    r"<script[^>]*type=[\"']application/ld\+json[\"'][^>]*>(.*?)</script>",
    re.I | re.S)
CANON_RE = re.compile(r"<link[^>]*rel=[\"']canonical[\"'][^>]*>", re.I)
ROBOTS_RE = re.compile(r"<meta[^>]*name=[\"'](?:robots|googlebot)[\"'][^>]*>", re.I)
TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


def clean(s):
    s = html.unescape(s or "")
    return WS_RE.sub(" ", TAG_RE.sub(" ", s)).strip()


def get(url, timeout=20):
    req = Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    t0 = time.time()
    try:
        with urlopen(req, timeout=timeout) as r:
            body = r.read(800000)
            headers = {k.lower(): v for k, v in r.headers.items()}
            return r.status, body, headers, time.time() - t0
    except HTTPError as e:
        try:
            body = e.read(800000)
        except Exception:
            body = b""
        return e.code, body, {}, time.time() - t0
    except Exception as e:
        return 0, b"", {"error": str(e)}, time.time() - t0


def audit_one(page, url, home_sig):
    status, body, headers, elapsed = get(url)
    text = body.decode("utf-8", errors="replace")
    m = TITLE_RE.search(text)
    title = clean(m.group(1)) if m else ""

    meta = ""
    for mm in re.finditer(r"<meta[^>]*>", text, re.I):
        tag = mm.group(0)
        if re.search(r'name=["\']description["\']', tag, re.I):
            hm = re.search(r'content=["\'](.*?)["\']', tag, re.I | re.S)
            if hm:
                meta = clean(hm.group(1))
                break

    h1s = [clean(x) for x in H1_RE.findall(text)]
    h1_text = h1s[0] if h1s else ""

    canonical_count = len(CANON_RE.findall(text))
    canonical = ""
    if canonical_count:
        cm = re.search(r'href=["\'](.*?)["\']', CANON_RE.findall(text)[0], re.I)
        canonical = clean(cm.group(1)) if cm else ""

    ld_blocks = SCRIPT_RE.findall(text)
    ld_valid = 0
    types = []
    url_bug = False
    if "https://https://" in text:
        url_bug = True
    for raw in ld_blocks:
        try:
            obj = json.loads(raw)
        except Exception:
            continue
        ld_valid += 1
        if isinstance(obj, dict):
            t = obj.get("@type")
            if isinstance(t, list):
                types.extend(str(x) for x in t)
            elif t:
                types.append(str(t))
        elif isinstance(obj, list):
            for o in obj:
                if isinstance(o, dict) and o.get("@type"):
                    types.append(str(o["@type"]))
    # keep order, dedupe
    seen = set()
    types_u = []
    for t in types:
        if t not in seen:
            seen.add(t)
            types_u.append(t)

    soft = False
    sig = (title, h1_text, meta)
    if status == 200 and page != "/" and sig == home_sig:
        soft = True
    if status == 200 and page != "/" and body[:2000] == b"":
        soft = True

    x_robots = headers.get("x-robots-tag", "")
    if not x_robots:
        for mm in ROBOTS_RE.finditer(text):
            x_robots += " meta-robots"

    if status != 200:
        status_s = f"FAIL: HTTP {status}"
    elif soft:
        status_s = "FAIL: soft 404 (homepage body)"
    elif not meta:
        status_s = "FAIL: no meta"
    elif not h1s:
        status_s = "FAIL: no H1"
    elif ld_valid == 0:
        status_s = "FAIL: no valid JSON-LD"
    else:
        warns = []
        if len(title) < 50:
            warns.append(f"title {len(title)}")
        if len(meta) < 150:
            warns.append(f"meta {len(meta)}")
        if canonical_count != 1:
            warns.append(f"canonical {canonical_count}")
        if "noindex" in x_robots.lower():
            warns.append("noindex header")
        if url_bug:
            warns.append("schema URL bug")
        status_s = "WARN: " + "; ".join(warns) if warns else "OK"

    schema = "FAIL: no valid JSON-LD" if ld_valid == 0 else f"OK {ld_valid} ({'; '.join(types_u)})"
    h1_col = str(len(h1s))
    return {
        "page": page, "url": url, "http": status, "bytes": len(body),
        "title": title, "h1": h1_text, "h1_count": len(h1s),
        "meta": meta, "meta_len": len(meta), "ld_blocks": len(ld_blocks),
        "ld_valid": ld_valid, "ld_types": ";".join(types_u), "schema": schema,
        "canonical": canonical, "canonical_count": canonical_count,
        "x_robots": x_robots or "-", "soft404": soft, "url_bug": url_bug,
        "status": status_s, "secs": round(elapsed, 2),
    }


def main():
    rows_in = list(csv.DictReader(open(IN_CSV, encoding="utf-8")))
    jobs = [(r["page"], r["url"]) for r in rows_in]

    st, body, headers, _ = get(BASE + "/")
    home_title = clean(TITLE_RE.search(body.decode("utf-8", "replace")).group(1))
    home_h1 = clean(H1_RE.search(body.decode("utf-8", "replace")).group(1))
    home_meta = ""
    for mm in re.finditer(r"<meta[^>]*>", body.decode("utf-8", "replace"), re.I):
        tag = mm.group(0)
        if re.search(r'name=["\']description["\']', tag, re.I):
            hm = re.search(r'content=["\'](.*?)["\']', tag, re.I | re.S)
            if hm:
                home_meta = clean(hm.group(1))
                break
    home_sig = (home_title, home_h1, home_meta)
    print(f"homepage sig: title={len(home_title)} h1={home_h1[:60]!r} meta={len(home_meta)}", flush=True)

    results = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(audit_one, p, u, home_sig): (p, u) for p, u in jobs}
        for i, f in enumerate(as_completed(futs), 1):
            p, u = futs[f]
            try:
                results.append(f.result())
            except Exception as e:
                results.append({"page": p, "url": u, "http": 0, "bytes": 0, "title": "",
                                "h1": "", "h1_count": 0, "meta": "", "meta_len": 0,
                                "ld_blocks": 0, "ld_valid": 0, "ld_types": "",
                                "schema": "FAIL: error", "canonical": "",
                                "canonical_count": 0, "x_robots": "error",
                                "soft404": False, "url_bug": False,
                                "status": f"FAIL: {e}", "secs": 0})
            if i % 100 == 0:
                print(f"  {i}/{len(jobs)}", flush=True)

    results.sort(key=lambda r: jobs.index((r["page"], r["url"])) if (r["page"], r["url"]) in jobs else 999999)

    fields = ["page", "url", "http", "bytes", "title", "h1", "h1_count", "meta",
              "meta_len", "ld_blocks", "ld_valid", "ld_types", "schema", "canonical",
              "canonical_count", "x_robots", "soft404", "url_bug", "status", "secs"]
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in results:
            w.writerow({k: r.get(k, "") for k in fields})

    fails = [r for r in results if r["status"].startswith("FAIL")]
    warns = [r for r in results if r["status"].startswith("WARN")]
    oks = [r for r in results if r["status"] == "OK"]
    non200 = [r for r in results if r["http"] != 200]
    soft = [r for r in results if r["soft404"]]
    nometa = [r for r in results if not r["meta"]]
    noh1 = [r for r in results if r["h1_count"] == 0]
    bad_ld = [r for r in results if r["ld_valid"] == 0]
    urlbugs = [r for r in results if r["url_bug"]]
    no_canon = [r for r in results if r["canonical_count"] != 1]
    noindex = [r for r in results if "noindex" in r["x_robots"].lower()]

    print("\n=== SUMMARY ===")
    print(f"URLs checked: {len(results)}  elapsed {time.time()-t0:.1f}s")
    print(f"HTTP 200: {sum(1 for r in results if r['http'] == 200)}  non-200: {len(non200)}")
    print(f"Soft 404: {len(soft)}  No meta: {len(nometa)}  No H1: {len(noh1)}  Bad schema: {len(bad_ld)}")
    print(f"Schema URL bug: {len(urlbugs)}  No canonical: {len(no_canon)}  noindex: {len(noindex)}")
    print(f"FAIL: {len(fails)}  WARN: {len(warns)}  OK: {len(oks)}")
    print("\n=== FAIL PAGES ===")
    for r in fails:
        print(f"{r['page']:<48} {r['http']} title={r['title'][:50]!r} h1={r['h1_count']} meta={r['meta_len']} schema={r['schema'][:40]} :: {r['status']}")

    # ---------- search index ----------
    print("\n=== SEARCH INDEX ===")
    try:
        si_req = Request(BASE + "/search-index.json", headers={"User-Agent": UA})
        with urlopen(si_req, timeout=30) as resp:
            si = json.load(resp)
        entries = si.get("pages", si) if isinstance(si, dict) else si
        slugs = [e.get("slug", "") for e in entries]
        uniq = sorted(set(slugs))
        no_desc = sum(1 for e in entries if not e.get("description"))
        no_kw = sum(1 for e in entries if not e.get("keywords"))
        kw_string = sum(1 for e in entries if isinstance(e.get("keywords"), str))
        kw_array = sum(1 for e in entries if isinstance(e.get("keywords"), list))
        no_body_kw = sum(1 for e in entries if not e.get("body_keywords"))
        no_id = sum(1 for e in entries if e.get("id") is None)
        ids = sorted(e["id"] for e in entries if isinstance(e.get("id"), int))
        gaps = [i for i in range(min(ids), max(ids) + 1) if i not in ids] if ids else []

        indexed = set("/" + s if not s.startswith("/") else s for s in uniq)
        page_set = set("/" + r["page"].lstrip("/") for r in results)
        missing_from_index = sorted(page_set - indexed)
        extra_in_index = sorted(indexed - page_set)

        print(f"entries={len(entries)} unique={len(uniq)} duplicates={len(slugs)-len(uniq)}")
        print(f"no description={no_desc}  keywords missing={no_kw}  keywords string={kw_string}  keywords array={kw_array}")
        print(f"no body_keywords={no_body_kw}  no id={no_id}  id gaps={gaps[:10]}")
        print(f"live pages not in index: {len(missing_from_index)} {missing_from_index[:20]}")
        print(f"index slugs with no audited page: {len(extra_in_index)} {extra_in_index[:20]}")

        # local copy compare
        local = os.path.join(ROOT, "content", "search-index.json")
        if os.path.exists(local):
            a = open(local, "rb").read()
            print(f"local search-index bytes={len(a)} identical_to_live={a == json.dumps(si, indent=2, ensure_ascii=False).encode()}")

        # search page JS sanity: entry 0 fields
        print("entry0 keys:", sorted(entries[0].keys()) if entries else [])
    except Exception as e:
        print("SEARCH INDEX ERROR:", e)

    # ---------- markdown report ----------
    lines = []
    lines.append(f"# SEO Audit — {BASE}")
    lines.append("")
    lines.append(f"Run: 2026-12-05 16:34 EST | URLs checked: {len(results)} | Method: live HTTP fetch + stdlib HTML/JSON-LD parse")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| Metric | Count |")
    lines.append("|---|---|")
    lines.append(f"| URLs checked | {len(results)} |")
    lines.append(f"| HTTP 200 | {sum(1 for r in results if r['http'] == 200)} |")
    lines.append(f"| Non-200 | {len(non200)} |")
    lines.append(f"| Soft 404 (homepage body) | {len(soft)} |")
    lines.append(f"| No meta description | {len(nometa)} |")
    lines.append(f"| No H1 | {len(noh1)} |")
    lines.append(f"| Valid JSON-LD pages | {len(results)-len(bad_ld)} |")
    lines.append(f"| Schema URL bug (https://https://) | {len(urlbugs)} |")
    lines.append(f"| Canonical tag (exactly 1) | {sum(1 for r in results if r['canonical_count'] == 1)} |")
    lines.append(f"| X-Robots-Tag: noindex | {len(noindex)} |")
    lines.append(f"| **Core FAIL** | {len(fails)} |")
    lines.append(f"| WARN | {len(warns)} |")
    lines.append(f"| OK | {len(oks)} |")
    lines.append("")
    lines.append("## Critical failures")
    lines.append("")
    lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
    lines.append("|---|---|---|---|---|---|---|")
    for r in fails:
        t = r["title"].replace("|", "\\|")
        h = r["h1"].replace("|", "\\|")
        mt = f"{r['meta_len']} chars" if r["meta"] else "MISSING"
        lines.append(f"| {r['page']} | {r['http']} | {t[:120]} | {h[:120]} | {mt} | {r['schema'][:80]} | {r['status']} |")
    if not fails:
        lines.append("| — | — | — | — | — | — | No failures |")
    lines.append("")
    lines.append("## Search-index sync")
    lines.append("")
    try:
        lines.append(f"- Live entries: {len(entries)}; unique slugs: {len(uniq)}; duplicates: {len(slugs)-len(uniq)}")
        lines.append(f"- Entries with description: {len(entries)-no_desc}/{len(entries)}; with keywords: {len(entries)-no_kw}/{len(entries)}")
        lines.append(f"- keywords as string: {kw_string}; as array: {kw_array}; missing body_keywords: {no_body_kw}; missing id: {no_id}; id gaps: {gaps}")
        lines.append(f"- Live pages not in index: {len(missing_from_index)} ({', '.join(missing_from_index[:20]) if missing_from_index else 'none'})")
        lines.append(f"- Index slugs with no audited page: {len(extra_in_index)} ({', '.join(extra_in_index[:20]) if extra_in_index else 'none'})")
    except Exception:
        lines.append("- search-index.json could not be parsed")
    lines.append("")
    lines.append(f"Full per-page data: `SEO_AUDIT_2026-12-05_1634.csv`")
    lines.append("")
    open(OUT_MD, "w", encoding="utf-8").write("\n".join(lines))
    print(f"\nwrote {OUT_CSV}\nwrote {OUT_MD}")


if __name__ == "__main__":
    main()
