import json, re, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title = []
        self.in_h1 = False
        self.h1 = []
        self.h1_count = 0
        self.meta_desc = None
        self.ld = []
        self._in_ld = False
        self._ld_buf = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.in_h1 = True
            self.h1_count += 1
        elif tag == "meta" and a.get("name","").lower() == "description":
            self.meta_desc = a.get("content","")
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
            self.ld.append("".join(self._ld_buf))
    def handle_data(self, data):
        if self.in_title: self.title.append(data)
        if self.in_h1: self.h1.append(data)
        if self._in_ld: self._ld_buf.append(data)

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return 0, str(e).encode()

def strip(s):
    return re.sub(r"\s+", " ", s or "").strip()

def analyze(url):
    st, body = fetch(url)
    if st != 200 or not body:
        return {"url": url, "http": st, "title": "", "title_len": 0, "meta": "", "meta_len": 0,
                "h1": "", "h1_count": 0, "ld_blocks": 0, "ld_types": [], "ld_valid": False,
                "schema_ok": False, "status": "FAIL"}
    try:
        text = body.decode("utf-8", "replace")
    except Exception:
        text = body.decode("latin-1", "replace")
    p = P(); p.feed(text)
    title = strip("".join(p.title))
    h1 = strip("".join(p.h1))
    ld_types = []
    ld_valid = bool(p.ld)
    for raw in p.ld:
        try:
            obj = json.loads(raw)
            ld_valid = True
            if isinstance(obj, dict):
                ld_types.append(obj.get("@type") or obj.get("@type") or "unknown")
            elif isinstance(obj, list):
                for o in obj:
                    if isinstance(o, dict):
                        ld_types.append(o.get("@type") or "unknown")
        except Exception:
            ld_valid = False
    meta = p.meta_desc or ""
    has_faq = any("FAQPage" in t for t in ld_types)
    has_bc = any("BreadcrumbList" in t for t in ld_types)
    has_org = any("Organization" in t for t in ld_types)
    schema_ok = ld_valid and (has_org or has_faq or has_bc)
    problems = []
    if st != 200: problems.append("HTTP")
    if not title: problems.append("no title")
    elif not (10 <= len(title) <= 65): problems.append(f"title {len(title)}")
    if not meta: problems.append("no meta")
    elif not (80 <= len(meta) <= 165): problems.append(f"meta {len(meta)}")
    if not h1: problems.append("no h1")
    if p.h1_count != 1: problems.append(f"h1x{p.h1_count}")
    if not schema_ok: problems.append("schema")
    return {"url": url, "http": st, "title": title, "title_len": len(title), "meta": meta,
            "meta_len": len(meta), "h1": h1, "h1_count": p.h1_count, "ld_blocks": len(p.ld),
            "ld_types": ld_types, "ld_valid": ld_valid, "schema_ok": schema_ok,
            "status": "OK" if not problems else "WARN: " + "; ".join(problems)}

def main():
    out = {}
    # sitemap
    st, body = fetch(BASE + "/sitemap.xml")
    print("sitemap", st, len(body))
    text = body.decode("utf-8", "replace")
    urls = re.findall(r"<loc>\s*([^<]+?)\s*</loc>", text)
    print("sitemap urls", len(urls))
    # search index
    st2, body2 = fetch(BASE + "/search-index.json")
    print("si", st2, len(body2))
    si = json.loads(body2.decode("utf-8", "replace"))
    pages = si.get("pages", si) if isinstance(si, dict) else si
    si_slugs = [p.get("slug") for p in pages if isinstance(p, dict)]
    print("si pages", len(si_slugs))
    # Normalize sitemap URLs to slugs
    def slug(u):
        u = u.rstrip("/")
        if u.endswith("/index.html"): return u[:-10]
        if u.endswith("/index") or u == BASE: return ""
        if u.endswith(".html"): return u.split("/")[-1]
        return u.split("/")[-1]
    sitemap_slugs = sorted(set(slug(u) for u in urls))
    si_set = set(si_slugs)
    sm_set = set(sitemap_slugs)
    print("sitemap-only", len(sm_set - si_set))
    print("si-only", len(si_set - sm_set))
    print("sitemap-only sample", sorted(sm_set - si_set)[:10])
    print("si-only sample", sorted(si_set - sm_set)[:10])
    out["sitemap_only"] = sorted(sm_set - si_set)
    out["si_only"] = sorted(si_set - sm_set)

    todo = [BASE + "/" + s for s in sitemap_slugs]
    # ensure homepage included
    if BASE not in todo: todo.append(BASE)
    results = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(analyze, u): u for u in todo}
        for i, f in enumerate(as_completed(futs), 1):
            try: results.append(f.result())
            except Exception as e:
                results.append({"url": futs[f], "http": 0, "status": "ERR " + str(e)})
            if i % 100 == 0: print("checked", i, flush=True)
    out["results"] = results
    with open("audit_cron_results.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("total", len(results), "ok", sum(1 for r in results if r.get("status") == "OK"))
    print("http 200", sum(1 for r in results if r.get("http") == 200))
    for r in results:
        if r.get("status") != "OK":
            print("BAD", r.get("http"), r.get("url"), r.get("status"))

if __name__ == "__main__":
    main()