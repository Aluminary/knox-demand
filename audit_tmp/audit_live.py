import json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urljoin

BASE = sys.argv[1] if len(sys.argv) > 1 else "https://5cd66aa1.knox-demand.pages.dev"
OUT = sys.argv[2] if len(sys.argv) > 2 else "audit_tmp/audit_live.csv"
SI = "/tmp/si_live.json"

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = []
        self.in_title = False
        self.meta_desc = None
        self.meta_robots = None
        self.h1 = []
        self.in_h1 = False
        self.ld = []
        self.in_ld = False
        self.ld_buf = []
        self.canonical = None
    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.in_h1 = True
        elif tag == "meta":
            n = (a.get("name") or "").lower()
            if n == "description" and self.meta_desc is None:
                self.meta_desc = a.get("content", "")
            if n == "robots" and self.meta_robots is None:
                self.meta_robots = a.get("content", "")
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical":
            self.canonical = a.get("href", "")
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.in_ld = True
            self.ld_buf = []
    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h1":
            self.in_h1 = False
        elif tag == "script" and self.in_ld:
            self.in_ld = False
            txt = "".join(self.ld_buf).strip()
            if txt:
                self.ld.append(txt)
    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
        if self.in_h1:
            self.h1.append(data)
        if self.in_ld:
            self.ld_buf.append(data)

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def one(slug):
    url = BASE + "/" + re.sub(r"\.html?$", "", slug)
    row = {"slug": slug, "url": url, "status": "", "final_url": "", "title": "",
           "meta": "", "h1": "", "meta_robots": "", "canonical": "", "x_robots": "",
           "ld_blocks": 0, "ld_valid": 0, "ld_types": "", "error": ""}
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-audit/1.0)"})
    try:
        with urlopen(req, timeout=25) as r:
            row["status"] = r.status
            row["final_url"] = r.geturl()
            row["x_robots"] = r.headers.get("X-Robots-Tag", "")
            raw = r.read(400000).decode("utf-8", "replace")
    except Exception as e:
        row["error"] = f"{type(e).__name__}: {e}"[:200]
        return row
    p = P()
    try:
        p.feed(raw)
    except Exception:
        pass
    row["title"] = clean("".join(p.title))
    row["meta"] = clean(p.meta_desc)
    row["h1"] = clean("".join(p.h1))
    row["meta_robots"] = clean(p.meta_robots)
    row["canonical"] = p.canonical
    row["ld_blocks"] = len(p.ld)
    types = []
    for block in p.ld:
        try:
            obj = json.loads(block)
            row["ld_valid"] += 1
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
        except Exception:
            pass
    row["ld_types"] = ";".join(dict.fromkeys(types))
    return row

def main():
    d = json.load(open(SI))
    slugs = [p["slug"] for p in d["pages"]]
    print(f"pages in search index: {len(slugs)}", flush=True)
    rows = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(one, s): s for s in slugs}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                rows.append(f.result())
            except Exception as e:
                rows.append({"slug": futs[f], "error": str(e)[:200]})
            if i % 100 == 0:
                print(f"  {i}/{len(slugs)} ({time.time()-t0:.0f}s)", flush=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        import csv
        w = csv.DictWriter(fh, fieldnames=["slug","url","status","final_url","title","meta","h1","meta_robots","canonical","x_robots","ld_blocks","ld_valid","ld_types","error"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in w.fieldnames})
    print(f"done: {len(rows)} rows in {time.time()-t0:.0f}s -> {OUT}")

if __name__ == "__main__":
    main()