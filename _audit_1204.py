import json, os, re, hashlib, time
import urllib.request, urllib.error
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor, as_completed

os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"
OUT_JSON = "_audit_2026-12-04.json"
OUT_CSV = "_audit_2026-12-04.csv"

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_h1 = False
        self.title = ""
        self.h1 = ""
        self.h1_count = 0
        self.meta_desc = None
        self.ld_blocks = []
        self._in_ld = False
        self._ld_buf = []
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
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Encoding": "identity",
    })
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read()
            return r.status, r.geturl(), body
    except urllib.error.HTTPError as e:
        try:
            body = e.read()
        except Exception:
            body = b""
        return e.code, url, body
    except Exception as e:
        return None, url, str(e).encode()

def audit_slug(slug):
    url = BASE + "/" + slug
    status, final, body = fetch(url)
    if body is None:
        return {"slug": slug, "url": url, "status": status, "error": final[:200] if isinstance(final, str) else final}
    text = body.decode("utf-8", "replace")
    p = Parser()
    try:
        p.feed(text)
        p.close()
    except Exception:
        pass
    ld_types = []
    ld_valid = 0
    for block in p.ld_blocks:
        try:
            obj = json.loads(block)
            ld_valid += 1
            if isinstance(obj, dict):
                ld_types.append(obj.get("@type") or obj.get("@graph") and "graph" or "unknown")
            elif isinstance(obj, list):
                for o in obj:
                    if isinstance(o, dict):
                        ld_types.append(o.get("@type") or "unknown")
        except Exception:
            ld_types.append("INVALID_JSON")
    return {
        "slug": slug,
        "url": url,
        "final_url": final,
        "status": status,
        "bytes": len(body),
        "md5": hashlib.md5(body).hexdigest(),
        "title": p.title.strip(),
        "meta_desc": p.meta_desc,
        "h1": p.h1.strip(),
        "h1_count": p.h1_count,
        "ld_blocks": len(p.ld_blocks),
        "ld_valid": ld_valid,
        "ld_types": ld_types,
    }

def main():
    req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        si = json.load(r)
    slugs = [p["slug"] for p in si["pages"]]
    print("pages to check:", len(slugs))

    results = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(audit_slug, s): s for s in slugs}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                results.append(f.result())
            except Exception as e:
                results.append({"slug": futs[f], "error": str(e)})
            if i % 100 == 0:
                print(f"  {i}/{len(slugs)} ({time.time()-t0:.0f}s)")
    print("done in %.1fs" % (time.time() - t0))

    # homepage baseline for fallback detection
    home = next((r for r in results if r.get("slug") == "index.html"), None)
    home_md5 = home.get("md5") if home else None
    for r in results:
        r["is_fallback"] = bool(home_md5 and r.get("md5") == home_md5 and r.get("slug") not in ("index.html",))

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)

    # CSV
    import csv
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["slug", "http", "final_url", "title", "h1", "meta_desc", "ld_blocks", "ld_valid", "ld_types", "fallback", "bytes"])
        for r in results:
            w.writerow([r.get("slug"), r.get("status"), r.get("final_url", ""), (r.get("title") or "").replace("\n", " ")[:200],
                       (r.get("h1") or "").replace("\n", " ")[:200], (r.get("meta_desc") or "").replace("\n", " ")[:300],
                       r.get("ld_blocks"), r.get("ld_valid"), ";".join(map(str, r.get("ld_types", []))),
                       r.get("is_fallback", False), r.get("bytes")])

    # summary
    total = len(results)
    ok = sum(1 for r in results if r.get("status") == 200)
    bad = [r for r in results if r.get("status") != 200]
    fallback = [r for r in results if r.get("is_fallback")]
    no_title = [r for r in results if not (r.get("title") or "").strip()]
    no_meta = [r for r in results if not (r.get("meta_desc") or "").strip()]
    no_h1 = [r for r in results if not (r.get("h1") or "").strip()]
    ld_bad = [r for r in results if not (r.get("ld_blocks") or 0) or r.get("ld_valid") != r.get("ld_blocks")]
    print(f"\n=== SUMMARY ===\ntotal={total} http200={ok} non200={len(bad)} fallback={len(fallback)}")
    print(f"no_title={len(no_title)} no_meta={len(no_meta)} no_h1={len(no_h1)} ld_problem={len(ld_bad)}")
    print("\nNON-200:")
    for r in bad[:50]:
        print(" ", r.get("slug"), r.get("status"), r.get("error", ""))
    print("\nFALLBACK (200 but homepage content):", len(fallback))
    for r in fallback[:50]:
        print(" ", r.get("slug"))
    print("\nNO TITLE:", len(no_title), [r.get('slug') for r in no_title][:20])
    print("NO META:", len(no_meta), [r.get('slug') for r in no_meta][:20])
    print("NO H1:", len(no_h1), [r.get('slug') for r in no_h1][:20])
    print("LD PROBLEMS:", len(ld_bad), [r.get('slug') for r in ld_bad][:20])

if __name__ == "__main__":
    main()