#!/usr/bin/env python3
"""Fresh SEO audit of 5cd66aa1.knox-demand.pages.dev (703 local HTML pages)."""
import json, os, re, sys, hashlib, concurrent.futures
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "https://5cd66aa1.knox-demand.pages.dev"
CONTENT = r"content"
OUT = "_audit_fresh_5cd.json"
UA = "Mozilla/5.0 (compatible; SEOAuditBot/1.0)"
TIMEOUT = 20

def get(path, timeout=TIMEOUT):
    url = BASE + ("" if path == "/" else "/" + path.lstrip("/"))
    req = Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json,*/*"})
    try:
        with urlopen(req, timeout=timeout) as r:
            return r.getcode(), r.geturl(), r.read(), r.headers.get("Content-Type", "")
    except HTTPError as e:
        return e.code, url, b"", e.headers.get("Content-Type", "") if e.headers else ""
    except Exception as e:
        return 0, url, str(e).encode(), ""

def text_of(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def parse_html(body):
    html = body.decode("utf-8", "replace")
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = text_of(m.group(1)) if m else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\' ]', html, re.S | re.I)
    desc = text_of(m.group(1)) if m else ""
    h1s = [text_of(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)]
    h1s = [h for h in h1s if h]
    ld = []
    for block in re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I):
        block = block.strip()
        if not block:
            continue
        try:
            ld.append(json.loads(block))
        except Exception:
            ld.append({"__invalid__": block[:120]})
    canonical = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html, re.S | re.I)
    return html, title, desc, h1s, ld, canonical.group(1) if canonical else ""

def jsonld_info(ld):
    types, invalid, ok = [], False, 0
    def walk(o):
        nonlocal ok, invalid
        if isinstance(o, dict):
            if "__invalid__" in o:
                invalid = True
                return
            t = o.get("@type")
            if isinstance(t, list):
                types.extend(t)
            elif t:
                types.append(t)
            ok += 1
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for x in ld:
        walk(x)
    return ok, invalid, ";".join(dict.fromkeys(types)) if types else ""

def main():
    pages = json.load(open(os.path.join(CONTENT, "search-index.json"), encoding="utf-8-sig")).get("pages", [])
    si_slugs = [p.get("slug") for p in pages]
    local = sorted(f for f in os.listdir(CONTENT) if f.lower().endswith(".html"))
    slugs = sorted(set(local) | set(si_slugs))
    print(f"local html={len(local)} si={len(si_slugs)} union={len(slugs)}")

    # Homepage baseline for fallback detection
    code, final, home_body, ctype = get("/")
    home_hash = hashlib.sha256(home_body).hexdigest()[:16]
    home_title = re.search(r"<title[^>]*>(.*?)</title>", home_body.decode("utf-8", "replace"), re.S | re.I)
    home_title = text_of(home_title.group(1)) if home_title else ""
    print(f"home: {code} {len(home_body)} bytes hash={home_hash} title={home_title[:60]!r}")

    def check(slug):
        code, final, body, ctype = get(slug)
        rec = {"slug": slug, "http": code, "final": final.replace(BASE, ""), "ctype": ctype, "bytes": len(body)}
        if code == 200 and body:
            html, title, desc, h1s, ld, canon = parse_html(body)
            h1_count = len(h1s)
            h1 = h1s[0] if h1s else ""
            okld, invalid, types = jsonld_info(ld)
            rec.update({
                "title": title, "desc": desc, "h1": h1, "h1_count": h1_count,
                "ld_blocks": len(ld), "ld_ok": okld, "ld_invalid": invalid, "ld_types": types,
                "canonical": canon,
                "title_len": len(title), "desc_len": len(desc),
                "homepage_fallback": (len(body) == len(home_body) and hashlib.sha256(body).hexdigest() == home_hash)
                or (title == home_title and len(body) == len(home_body)),
            })
            rec["sha"] = hashlib.sha256(body).hexdigest()[:16]
        else:
            rec.update({"title": "", "desc": "", "h1": "", "h1_count": 0, "ld_blocks": 0,
                        "ld_ok": 0, "ld_invalid": False, "ld_types": "", "canonical": "",
                        "title_len": 0, "desc_len": 0, "homepage_fallback": False, "sha": ""})
        return rec

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as ex:
        for i, r in enumerate(ex.map(check, slugs), 1):
            results.append(r)
            if i % 100 == 0:
                print(f"  ...{i}/{len(slugs)}")

    # Search-index metadata comparison
    si_by_slug = {p.get("slug"): p for p in pages}
    for r in results:
        e = si_by_slug.get(r["slug"])
        r["in_si"] = bool(e)
        if e:
            r["si_title"] = e.get("title", "")
            r["si_desc"] = e.get("description", "")
            r["si_has_desc"] = bool(e.get("description"))
            r["si_has_keywords"] = bool(e.get("keywords"))
            r["si_title_match"] = (e.get("title", "") == r.get("title", ""))
        else:
            r.update(si_title="", si_desc="", si_has_desc=False, si_has_keywords=False, si_title_match=False)

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"home_hash": home_hash, "home_title": home_title, "results": results}, f, indent=1, ensure_ascii=False)
    print("wrote", OUT, "results:", len(results))

if __name__ == "__main__":
    main()
