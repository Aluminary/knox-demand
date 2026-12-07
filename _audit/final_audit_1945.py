import json, os, re, hashlib, sys, time
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = os.environ.get("AUDIT_BASE", "https://5cd66aa1.knox-demand.pages.dev")
OUT = os.environ.get("AUDIT_OUT", "_audit/final_20261206_1945.json")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

CORE = [
    "index.html", "about.html", "browse.html", "contact.html", "glossary.html",
    "privacy.html", "search.html", "page08-electrical.html",
    "page500-story-home-journey.html", "page501-story-home-fixes-planting.html",
]

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def first(pattern, s, flags=re.S | re.I):
    m = re.search(pattern, s, flags)
    return clean(m.group(1)) if m else ""

def meta_content(html, name):
    # handles <meta name="description" content="..."> and content before name
    m = re.search(r'<meta[^>]*name=["\']' + re.escape(name) + r'["\'][^>]*>', html, re.I)
    if m:
        tag = m.group(0)
        cm = re.search(r'content=["\'](.*?)["\']', tag, re.S | re.I)
        if cm:
            return clean(cm.group(1))
    m = re.search(r'<meta[^>]*content=["\'](.*?)["\'][^>]*name=["\']' + re.escape(name) + r'["\']', html, re.S | re.I)
    return clean(m.group(1)) if m else ""

def parse(html):
    title = first(r"<title[^>]*>(.*?)</title>", html)
    desc = meta_content(html, "description")
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    h1_clean = [clean(re.sub(r"<[^>]+>", " ", x)) for x in h1s]
    ld_blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
    types, invalid, malformed, faq_q, article_fields = [], 0, set(), 0, []
    for block in ld_blocks:
        try:
            obj = json.loads(block.strip())
        except Exception:
            invalid += 1
            continue
        nodes = [obj]
        if isinstance(obj, dict) and "@graph" in obj:
            nodes = [obj] + (obj.get("@graph") or [])
        elif isinstance(obj, list):
            nodes = obj
        for n in nodes:
            if not isinstance(n, dict):
                continue
            t = n.get("@type")
            if isinstance(t, list):
                types += t
            elif t:
                types.append(t)
            s = json.dumps(n)
            if "https://https://" in s or "pages.dev.pages.dev" in s:
                malformed.add("host")
            if t == "FAQPage":
                for q in (n.get("mainEntity") or []):
                    if isinstance(q, dict) and q.get("@type") == "Question":
                        faq_q += 1
            if t == "Article":
                article_fields.append({
                    k: (k in n) for k in ("headline", "image", "datePublished", "author", "publisher", "mainEntityOfPage")
                })
    canonical = first(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html)
    if not canonical:
        canonical = first(r'<link[^>]+href=["\'](.*?)["\'][^>]*rel=["\']canonical["\']', html)
    xrobots = ""
    return {
        "title": title, "title_len": len(title), "meta": desc, "meta_len": len(desc),
        "h1": h1_clean[0] if h1_clean else "", "h1_count": len(h1_clean),
        "ld_blocks": len(ld_blocks), "ld_valid": len(ld_blocks) - invalid,
        "ld_invalid": invalid, "ld_types": types, "malformed_host": bool(malformed),
        "faq_questions": faq_q, "article_fields": article_fields,
        "canonical": canonical,
    }

def fetch(path):
    url = BASE + ("" if path in ("", "/") else "/" + path.lstrip("/"))
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            b = r.read()
            return path, r.status, b, dict(r.headers)
    except urllib.error.HTTPError as e:
        return path, e.code, b"", {}
    except Exception as e:
        return path, "ERR", repr(e).encode(), {}

def main():
    index = json.load(open("search-index.json", encoding="utf-8"))["pages"]
    si_slugs = [p["slug"] for p in index]
    paths = list(dict.fromkeys(["index.html"] + si_slugs + CORE))
    print("paths to fetch:", len(paths), flush=True)

    results = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        for i, (path, status, body, headers) in enumerate(ex.map(fetch, paths), 1):
            rec = {"path": path, "url": BASE + ("" if path in ("", "/") else "/" + path.lstrip("/")), "http": status, "bytes": len(body)}
            rec["md5"] = hashlib.md5(body).hexdigest()
            rec["x_robots"] = headers.get("x-robots-tag", "")
            rec["content_type"] = headers.get("content-type", "")
            if status == 200 and body:
                html = body.decode("utf-8", "ignore")
                rec.update(parse(html))
                rec["homepage_md5"] = None
            else:
                rec.update({"title": "", "title_len": 0, "meta": "", "meta_len": 0, "h1": "", "h1_count": 0,
                            "ld_blocks": 0, "ld_valid": 0, "ld_invalid": 0, "ld_types": [], "malformed_host": False,
                            "faq_questions": 0, "article_fields": [], "canonical": ""})
            results.append(rec)
            if i % 100 == 0:
                print("...", i, flush=True)

    # homepage reference for soft-404 detection
    home = next((r for r in results if r["path"] == "index.html"), None)
    if home and home["http"] == 200:
        for r in results:
            if r["path"] != "index.html" and r["http"] == 200 and r["md5"] == home["md5"]:
                r["soft_404"] = True
            else:
                r["soft_404"] = False

    si_by_slug = {}
    for p in index:
        slug = p["slug"]
        si_by_slug[slug] = p

    for r in results:
        slug = r["path"][:-5] if r["path"].endswith(".html") else r["path"]
        if slug == "index":
            slug = "index.html"
        r["si_slug"] = slug
        entry = si_by_slug.get(slug)
        r["in_si"] = entry is not None
        if entry:
            r["si_title"] = entry.get("title", "")
            r["si_desc"] = entry.get("description", "")
            r["si_empty_desc"] = not bool(entry.get("description"))
            r["si_no_id"] = not entry.get("id")
            r["title_differs"] = bool(r.get("title")) and r["title"] != entry.get("title")
        else:
            r["si_title"] = r["si_desc"] = ""
            r["si_empty_desc"] = None
            r["si_no_id"] = None
            r["title_differs"] = False

    json.dump(results, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", OUT, len(results))
    print("http counts:", {s: sum(1 for r in results if r["http"] == s) for s in set(r["http"] for r in results)})
    print("soft 404:", [r["path"] for r in results if r.get("soft_404")])
    print("in si:", sum(1 for r in results if r.get("in_si")), "not:", [r["path"] for r in results if not r.get("in_si")])

if __name__ == "__main__":
    main()
