import json, os, re, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False; self.title = []
        self.in_h1 = False; self.h1 = []; self.h1_count = 0
        self.meta_desc = None
        self.ld = []; self._in_ld = False; self._ld_buf = []
        self.canonical = None
        self.og_url = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_title = True
        elif tag == "h1":
            self.in_h1 = True; self.h1_count += 1
        elif tag == "meta" and a.get("name","").lower() == "description":
            self.meta_desc = a.get("content","")
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical":
            self.canonical = a.get("href")
        elif tag == "meta" and (a.get("property") or "").lower() == "og:url":
            self.og_url = a.get("content")
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._in_ld = True; self._ld_buf = []
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        elif tag == "h1": self.in_h1 = False
        elif tag == "script" and self._in_ld:
            self._in_ld = False; self.ld.append("".join(self._ld_buf))
    def handle_data(self, data):
        if self.in_title: self.title.append(data)
        if self.in_h1: self.h1.append(data)
        if self._in_ld: self._ld_buf.append(data)

def strip(s): return re.sub(r"\s+", " ", s or "").strip()

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, url, b""
    except Exception as e:
        return 0, url, str(e).encode()

def analyze(url, variant):
    st, final, body = fetch(url)
    rec = {"slug": variant, "url": url, "http": st, "final": final.replace(BASE, ""), "title": "", "title_len": 0,
           "meta": "", "meta_len": 0, "h1": "", "h1_count": 0, "ld_blocks": 0, "ld_types": [],
           "ld_valid": False, "schema_ok": False, "canonical": None, "og_url": None,
           "bad_host": 0, "status": "FAIL"}
    if st != 200 or not body:
        rec["status"] = f"HTTP {st}"
        return rec
    text = body.decode("utf-8", "replace")
    p = P(); p.feed(text)
    title = strip("".join(p.title)); meta = p.meta_desc or ""; h1 = strip("".join(p.h1))
    ld_types = []; ld_valid = bool(p.ld)
    for raw in p.ld:
        try:
            obj = json.loads(raw); ld_valid = True
            if isinstance(obj, dict): ld_types.append(obj.get("@type") or "unknown")
            elif isinstance(obj, list):
                for o in obj:
                    if isinstance(o, dict): ld_types.append(o.get("@type") or "unknown")
        except Exception:
            ld_valid = False
    bad = text.count("https://https://") + text.count("https://.knox-demand")
    has_faq = any("FAQPage" in t for t in ld_types)
    has_bc = any("BreadcrumbList" in t for t in ld_types)
    has_org = any("Organization" in t for t in ld_types)
    schema_ok = ld_valid and (has_faq or has_bc or has_org)
    rec.update(title=title, title_len=len(title), meta=meta, meta_len=len(meta), h1=h1, h1_count=p.h1_count,
               ld_blocks=len(p.ld), ld_types=ld_types, ld_valid=ld_valid, schema_ok=schema_ok,
               canonical=p.canonical, og_url=p.og_url, bad_host=bad)
    issues = []
    if st != 200: issues.append(f"HTTP {st}")
    if not title: issues.append("no title")
    elif not (10 <= len(title) <= 65): issues.append(f"title {len(title)}")
    if not meta: issues.append("no meta")
    elif not (70 <= len(meta) <= 165): issues.append(f"meta {len(meta)}")
    if not h1: issues.append("no h1")
    if p.h1_count != 1: issues.append(f"h1x{p.h1_count}")
    if not schema_ok: issues.append("schema")
    if bad: issues.append(f"badhost{bad}")
    rec["issues"] = "; ".join(issues)
    rec["status"] = "OK" if not issues else "WARN: " + rec["issues"]
    return rec

def main():
    d = json.load(open('content/search-index.json'))
    pages = d['pages'] if isinstance(d, dict) and 'pages' in d else d
    si_slugs = [p.get('slug') for p in pages if isinstance(p, dict) and p.get('slug')]
    files = sorted(f for f in os.listdir('content') if f.endswith('.html'))
    print("content", len(files), "si", len(si_slugs))
    # Crawl content pages at extensionless canonical
    todos = []
    for f in files:
        slug = f[:-5]
        todos.append((BASE + "/" + slug, slug))
    # Also crawl every search-index slug in both forms
    for s in si_slugs:
        todos.append((BASE + "/" + s, s + " [html]"))
        todos.append((BASE + "/" + s[:-5] if s.endswith('.html') else BASE + "/" + s, s + " [plain]"))
    # dedupe by url
    seen = set(); jobs = []
    for u, label in todos:
        if u not in seen:
            seen.add(u); jobs.append((u, label))
    print("jobs", len(jobs))
    results = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(analyze, u, lab): (u, lab) for u, lab in jobs}
        for i, f in enumerate(as_completed(futs), 1):
            u, lab = futs[f]
            try: results.append(f.result())
            except Exception as e:
                results.append({"slug": lab, "url": u, "http": 0, "status": "ERR " + str(e)})
            if i % 100 == 0: print("checked", i, flush=True)
    results.sort(key=lambda r: (r.get("http") != 200, r.get("slug", "")))
    json.dump(results, open("audit_cron_full.json", "w"), indent=1)
    print("total", len(results), "200", sum(1 for r in results if r.get("http") == 200))
    bad = [r for r in results if r.get("status") != "OK"]
    print("non-OK", len(bad))
    for r in bad[:80]:
        print(r.get("http"), r.get("slug"), "|", r.get("status"), "|", r.get("title", "")[:60])
    # search index slug resolution
    print("\nsearch index slugs:", len(si_slugs))
    print("si .html not 200:", [(r['slug'], r['http']) for r in results if r.get('slug','').endswith(' [html]') and r.get('http') != 200][:20])
    print("si plain not 200:", [(r['slug'], r['http']) for r in results if r.get('slug','').endswith(' [plain]') and r.get('http') != 200][:20])

if __name__ == "__main__":
    main()