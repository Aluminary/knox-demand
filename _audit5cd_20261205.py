import csv, hashlib, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:/Users/Nathans first comput/knox"
CONTENT = os.path.join(ROOT, "content")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
TS = "2026-12-05_1600"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title = []
        self.in_h1 = False
        self.h1 = []
        self.h1_count = 0
        self.meta_desc = []
        self.canonical = []
        self.ld = []
        self._in_ld = False
        self._ld_buf = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.in_h1 = True
            self.h1_count += 1
        elif tag == "meta" and a.get("name", "").lower() == "description":
            self.meta_desc.append(a.get("content", ""))
        elif tag == "link" and a.get("rel", "").lower() == "canonical":
            self.canonical.append(a.get("href", ""))
        elif tag == "script" and "ld+json" in a.get("type", "").lower():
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
        if self.in_title:
            self.title.append(data)
        if self.in_h1:
            self.h1.append(data)
        if self._in_ld:
            self._ld_buf.append(data)


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def fetch(url):
    req = Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urlopen(req, timeout=25) as r:
            return r.status, r.geturl(), r.read(), dict(r.headers)
    except HTTPError as e:
        return e.code, url, b"", dict(e.headers or {})
    except Exception as e:
        return 0, url, b"", {}


def parse_html(body):
    text = body.decode("utf-8", "replace")
    p = PageParser()
    try:
        p.feed(text)
    except Exception:
        pass
    ld_valid = True
    ld_types = []
    for raw in p.ld:
        raw = raw.strip()
        if not raw:
            ld_valid = False
            continue
        try:
            obj = json.loads(raw)
        except Exception:
            ld_valid = False
            continue
        if isinstance(obj, dict):
            ld_types.append(obj.get("@type") or "unknown")
        elif isinstance(obj, list):
            for o in obj:
                if isinstance(o, dict):
                    ld_types.append(o.get("@type") or "unknown")
        else:
            ld_valid = False
    h1 = clean(" ".join(p.h1))
    return {
        "title": clean("".join(p.title)),
        "meta": p.meta_desc[0] if p.meta_desc else "",
        "meta_count": len(p.meta_desc),
        "h1": h1,
        "h1_count": p.h1_count,
        "ld_blocks": len(p.ld),
        "ld_valid": ld_valid and len(p.ld) > 0,
        "ld_types": ld_types,
        "canonical": p.canonical[0] if p.canonical else "",
        "canonical_count": len(p.canonical),
    }


def analyze(url, path, home_hash):
    st, final, body, hdr = fetch(url)
    rec = {
        "page": path,
        "url": url,
        "http": st,
        "bytes": len(body),
        "final": final.replace(BASE, ""),
        "x_robots": (hdr.get("x-robots-tag") or "").strip(),
        "soft404": False,
    }
    if st != 200 or not body:
        rec.update(title="", meta="", h1="", h1_count=0, ld_blocks=0, ld_valid=False, ld_types=[],
                   canonical="", canonical_count=0, schema="MISSING", status="FAIL: HTTP %s" % st)
        return rec

    h = hashlib.sha256(body).hexdigest()
    rec["soft404"] = (h == home_hash and path not in ("/", "/index.html"))
    d = parse_html(body)
    rec.update(d)
    rec["schema"] = ("OK %d (%s)" % (len(d["ld_types"]), ", ".join(d["ld_types"][:4])) if d["ld_valid"]
                     else ("INVALID" if d["ld_blocks"] else "MISSING"))

    issues = []
    if rec["soft404"]:
        issues.append("soft 404 (homepage body)")
    if not d["title"]:
        issues.append("no title")
    if not d["meta"]:
        issues.append("no meta")
    elif len(d["meta"]) < 150:
        issues.append("meta %d" % len(d["meta"]))
    elif len(d["meta"]) > 160:
        issues.append("meta %d" % len(d["meta"]))
    if d["h1_count"] == 0:
        issues.append("no H1")
    elif d["h1_count"] > 1:
        issues.append("multiple H1 (%d)" % d["h1_count"])
    if not d["ld_valid"]:
        issues.append("no/invalid schema")
    if len(d["title"]) < 50:
        issues.append("title %d" % len(d["title"]))
    elif len(d["title"]) > 60:
        issues.append("title %d" % len(d["title"]))
    if d["canonical_count"] != 1:
        issues.append("canonical %d" % d["canonical_count"])
    if rec["x_robots"].lower() == "noindex":
        issues.append("noindex header")
    if issues:
        bad = any(i.startswith(("soft", "no title", "no meta", "no H1", "multiple", "no/invalid", "HTTP")) for i in issues)
        rec["status"] = ("FAIL: " if bad else "WARN: ") + "; ".join(issues)
    else:
        rec["status"] = "OK"
    return rec


def main():
    os.chdir(ROOT)
    files = sorted(f for f in os.listdir(CONTENT) if f.endswith(".html"))
    # homepage body for soft-404 detection
    st, _, home_body, _ = fetch(BASE + "/")
    home_hash = hashlib.sha256(home_body).hexdigest() if st == 200 else ""
    print("home", st, len(home_body), "files", len(files), flush=True)

    jobs = [(BASE + "/", "/")]
    for f in files:
        jobs.append((BASE + "/" + f, "/" + f))

    results = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(analyze, u, p, home_hash): (u, p) for u, p in jobs}
        for i, fut in enumerate(as_completed(futs), 1):
            u, p = futs[fut]
            try:
                results.append(fut.result())
            except Exception as e:
                results.append({"page": p, "url": u, "http": 0, "status": "ERR " + str(e)})
            if i % 100 == 0:
                print("checked", i, "%.0fs" % (time.time() - t0), flush=True)

    results.sort(key=lambda r: (r.get("http") != 200, r.get("page", "")))
    csv_path = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1600.csv")
    md_path = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1600.md")
    json_path = os.path.join(ROOT, "_audit_5cd_20261205.json")
    fields = ["page", "url", "http", "bytes", "title", "h1", "h1_count", "meta", "meta_len",
              "ld_blocks", "ld_valid", "ld_types", "schema", "canonical", "canonical_count",
              "x_robots", "soft404", "status"]
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in results:
            row = dict(r)
            row["meta_len"] = len(r.get("meta", ""))
            row["ld_types"] = ";".join(r.get("ld_types", []))
            w.writerow(row)
    json.dump(results, open(json_path, "w"), indent=1)

    ok = [r for r in results if r.get("status") == "OK"]
    fails = [r for r in results if str(r.get("status", "")).startswith("FAIL")]
    warns = [r for r in results if str(r.get("status", "")).startswith("WARN")]
    print("\nTOTAL", len(results), "OK", len(ok), "FAIL", len(fails), "WARN", len(warns))
    print("non200", sum(1 for r in results if r.get("http") != 200))
    print("soft404", sum(1 for r in results if r.get("soft404")))
    print("no meta", sum(1 for r in results if not r.get("meta")))
    print("no h1", sum(1 for r in results if r.get("h1_count") == 0))
    print("schema missing/invalid", sum(1 for r in results if not r.get("ld_valid")))
    print("no canonical", sum(1 for r in results if r.get("canonical_count") != 1))
    print("noindex", sum(1 for r in results if (r.get("x_robots") or "").lower() == "noindex"))
    print("title<50", sum(1 for r in results if len(r.get("title", "")) < 50))
    print("title>60", sum(1 for r in results if len(r.get("title", "")) > 60))
    print("meta<150", sum(1 for r in results if len(r.get("meta", "")) < 150))
    print("meta>160", sum(1 for r in results if len(r.get("meta", "")) > 160))
    print("csv", csv_path)


if __name__ == "__main__":
    main()
