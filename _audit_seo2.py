import json, os, re, sys, time
import urllib.request, urllib.error, urllib.parse
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
OUT_JSON = "_audit_2026-12-04.json"
OUT_CSV = "_audit_2026-12-04.csv"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
TIMEOUT = 25

class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_h1 = False
        self.h1_count = 0
        self.title = ""
        self.h1 = ""
        self.meta_desc = None
        self.ld_blocks = []
        self._in_ld = False
        self._ld_buf = []
        self._ld_type = None
        self._ld_name = None
        self._buf = []
        self.script_types = {}
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.in_h1 = True
            self.h1_count += 1
        elif tag == "meta" and a.get("name", "").lower() == "description":
            self.meta_desc = a.get("content")
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._in_ld = True
            self._ld_buf = []
            self._ld_type = a.get("type")
        elif tag == "a" and "href" in a:
            self.links.append(a["href"])
    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h1":
            self.in_h1 = False
        elif tag == "script" and self._in_ld:
            self._in_ld = False
            self.ld_blocks.append("".join(self._ld_buf))
    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_h1:
            self.h1 += data
        if self._in_ld:
            self._ld_buf.append(data)

def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
        "Accept-Encoding": "identity",
    })
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        try:
            return e.code, url, e.read()
        except Exception:
            return e.code, url, b""
    except Exception as e:
        return None, url, str(e).encode()

def norm_url(u, base=BASE):
    p = urllib.parse.urlparse(u)
    path = p.path
    if path == "":
        path = "/index.html"
    if path.endswith("/"):
        path += "index.html"
    if path.startswith("/index.html"):
        path = "/index.html"
    return urllib.parse.urlunparse(("https", p.netloc, path, "", "", ""))

def audit(slug, url=None):
    url = url or (BASE + "/" + slug)
    status, final, body = fetch(url)
    if body is None:
        return {"slug": slug, "url": url, "status": status, "error": "unreachable"}
    text = body.decode("utf-8", "replace")
    p = Parser()
    try:
        p.feed(text)
        p.close()
    except Exception:
        pass
    ld_types = []
    ld_ok = 0
    ld_bad = []
    for i, block in enumerate(p.ld_blocks):
        try:
            obj = json.loads(block)
        except Exception as e:
            ld_bad.append("json")
            continue
        if isinstance(obj, dict):
            items = [obj]
        elif isinstance(obj, list):
            items = obj
        else:
            ld_bad.append("type")
            continue
        for o in items:
            if not isinstance(o, dict) or "@type" not in o:
                ld_bad.append("notype")
            else:
                ld_types.append(o["@type"])
        ld_ok += 1
    return {
        "slug": slug,
        "url": url,
        "status": status,
        "final_url": final,
        "bytes": len(body),
        "md5": __import__("hashlib").md5(body).hexdigest(),
        "title": " ".join(p.title.split()),
        "meta_desc": " ".join((p.meta_desc or "").split()),
        "h1": " ".join(p.h1.split()),
        "h1_count": p.h1_count,
        "ld_blocks": len(p.ld_blocks),
        "ld_valid": ld_ok,
        "ld_bad": len(ld_bad),
        "ld_types": ld_types,
        "links": p.links,
        "canonical": None,
    }

def main():
    # discover pages: search-index.json + crawl
    s_status, _, s_body = fetch(BASE + "/search-index.json")
    si_slugs = []
    if s_status == 200:
        try:
            si = json.loads(s_body.decode("utf-8", "replace"))
            pages = si.get("pages", si) if isinstance(si, dict) else si
            for item in pages:
                if isinstance(item, dict):
                    s = item.get("slug") or item.get("url")
                    if s:
                        if s.startswith("/"):
                            s = s[1:]
                        si_slugs.append(s.rstrip("/") or "index.html")
        except Exception as e:
            print("search-index parse error:", e)
    print("search-index pages:", len(si_slugs))

    seen = set(si_slugs)
    queue = ["/"]
    crawled = {}
    # seed with homepage links
    status, final, body = fetch(BASE + "/")
    if status == 200:
        p = Parser(); p.feed(body.decode("utf-8", "replace")); p.close()
        for href in p.links:
            u = urllib.parse.urljoin(BASE + "/", href)
            if urllib.parse.urlparse(u).netloc != urllib.parse.urlparse(BASE).netloc:
                continue
            if u.split("?")[0].endswith((".html", "/")) or "search-index" in u:
                seen.add(norm_url(u).replace(BASE + "/", "").lstrip("/") or "index.html")

    todo = list(seen)
    print("queued pages:", len(todo))

    results = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(audit, s): s for s in todo}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                results.append(f.result())
            except Exception as e:
                results.append({"slug": futs[f], "status": None, "error": str(e)})
            if i % 100 == 0:
                print(f"  {i}/{len(todo)} ({time.time()-t0:.0f}s)", flush=True)
    print("audit done %.1fs" % (time.time() - t0))

    home = next((r for r in results if r.get("slug") == "index.html"), None)
    home_md5 = home.get("md5") if home else None
    for r in results:
        r["is_fallback"] = bool(home_md5 and r.get("md5") == home_md5 and r.get("slug") != "index.html")

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)

    import csv
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["slug", "http", "final_url", "title", "h1", "meta_desc", "ld_blocks", "ld_valid", "ld_bad", "ld_types", "fallback", "bytes"])
        for r in results:
            w.writerow([r.get("slug"), r.get("status"), r.get("final_url", ""), (r.get("title") or "").replace("\n", " ")[:200],
                       (r.get("h1") or "").replace("\n", " ")[:200], (r.get("meta_desc") or "").replace("\n", " ")[:300],
                       r.get("ld_blocks"), r.get("ld_valid"), r.get("ld_bad"), ";".join(map(str, r.get("ld_types", []))),
                       r.get("is_fallback", False), r.get("bytes")])

    bad = [r for r in results if r.get("status") != 200]
    fallback = [r for r in results if r.get("is_fallback")]
    no_title = [r for r in results if not (r.get("title") or "").strip()]
    no_meta = [r for r in results if not (r.get("meta_desc") or "").strip()]
    no_h1 = [r for r in results if not (r.get("h1") or "").strip()]
    ld_bad = [r for r in results if (r.get("ld_blocks") or 0) == 0 or (r.get("ld_valid") or 0) != (r.get("ld_blocks") or 0)]
    print(f"\n=== SUMMARY ===\ntotal={len(results)} http200={len(results)-len(bad)} non200={len(bad)} fallback={len(fallback)}")
    print(f"no_title={len(no_title)} no_meta={len(no_meta)} no_h1={len(no_h1)} ld_problem={len(ld_bad)}")
    print("NON-200:", [(r.get("slug"), r.get("status")) for r in bad[:30]])
    print("FALLBACK:", [r.get("slug") for r in fallback[:30]])
    print("NO TITLE:", [r.get("slug") for r in no_title][:30])
    print("NO META:", [r.get("slug") for r in no_meta][:30])
    print("NO H1:", [r.get("slug") for r in no_h1][:30])
    print("LD PROBLEMS:", [(r.get("slug"), r.get("ld_blocks"), r.get("ld_valid"), r.get("ld_bad")) for r in ld_bad][:30])

if __name__ == "__main__":
    main()