#!/usr/bin/env python3
"""Audit live Knox Demand site: HTTP, title, meta description, H1, JSON-LD, search-index coverage."""
import json, os, re, sys, time
import urllib.request, urllib.error
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev/"
ROOT = r"C:\Users\Nathans first comput\knox"
OUT = os.path.join(ROOT, "_audit_run5")
os.makedirs(OUT, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title = []
        self.meta_desc = None
        self.h1 = []
        self.in_h1 = False
        self.ld = []
        self._ld = None
        self._h1txt = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.meta_desc = a.get("content")
        elif tag == "h1":
            self.in_h1 = True
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._ld = []

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h1":
            self.in_h1 = False
        elif tag == "script" and self._ld is not None:
            self.ld.append("".join(self._ld))
            self._ld = None

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
        if self.in_h1:
            self._h1txt.append(data)
        if self._ld is not None:
            self._ld.append(data)


def norm(s):
    return re.sub(r"\s+", " ", (s or "")).strip()


def fetch(path):
    url = BASE + path
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            status = r.getcode()
            body = r.read().decode("utf-8", "replace")
            return status, body, None
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "replace")
        except Exception:
            body = ""
        return e.code, body, f"HTTP {e.code}"
    except Exception as e:
        return None, "", str(e)


def parse(body):
    p = Page()
    try:
        p.feed(body)
    except Exception:
        pass
    title = norm("".join(p.title))
    h1 = norm("".join(p._h1txt))
    ld_types = []
    ld_bad = 0
    for raw in p.ld:
        try:
            data = json.loads(raw)
            items = data if isinstance(data, list) else [data]
            for d in items:
                if isinstance(d, dict) and d.get("@type"):
                    t = d["@type"]
                    ld_types.append(t if isinstance(t, str) else ",".join(t))
        except Exception:
            ld_bad += 1
    return title, p.meta_desc or "", h1, ld_types, ld_bad


def main():
    idx = json.load(open(os.path.join(ROOT, "content", "search-index.json"), encoding="utf-8"))
    pages = idx.get("pages", [])
    slugs = [p["slug"] for p in pages]
    print(f"search-index pages: {len(slugs)} unique: {len(set(slugs))}")

    results = {}
    t0 = time.time()
    with ThreadPoolExecutor_(None) as ex:
        pass
    from concurrent.futures import ThreadPoolExecutor

    def work(slug):
        st, body, err = fetch(slug)
        if body:
            title, meta, h1, types, ld_bad = parse(body)
        else:
            title, meta, h1, types, ld_bad = "", "", "", [], 0
        return slug, st, title, meta, h1, types, ld_bad, err

    with ThreadPoolExecutor(max_workers=16) as ex:
        for i, (slug, st, title, meta, h1, types, ld_bad, err) in enumerate(ex.map(work, slugs), 1):
            results[slug] = dict(status=st, title=title, meta=meta, h1=h1,
                                schema=types, ld_bad=ld_bad, err=err)
            if i % 50 == 0:
                print(f"  {i}/{len(slugs)} checked", flush=True)

    # all html files on disk (deploy dir = content/)
    disk = sorted(f for f in os.listdir(os.path.join(ROOT, "content"))
                  if f.lower().endswith(".html"))
    missing_from_index = [f for f in disk if f not in set(slugs)]
    extra_in_index = [s for s in slugs if s not in set(disk)]

    rows = []
    bad = []
    for slug in slugs:
        r = results[slug]
        problems = []
        if r["status"] != 200:
            problems.append(f"HTTP {r['status']}")
        if not r["title"]:
            problems.append("no title")
        elif not (15 <= len(r["title"]) <= 70):
            problems.append(f"title len {len(r['title'])}")
        if not r["meta"]:
            problems.append("no meta")
        elif not (50 <= len(r["meta"]) <= 180):
            problems.append(f"meta len {len(r['meta'])}")
        if not r["h1"]:
            problems.append("no H1")
        if not r["schema"]:
            problems.append("no schema")
        if r["ld_bad"]:
            problems.append(f"bad ld {r['ld_bad']}")
        if r["err"]:
            problems.append(r["err"][:80])
        rows.append(dict(slug=slug, status=r["status"], title=r["title"], h1=r["h1"],
                         meta=r["meta"], schema=";".join(r["schema"]), status_ok="OK" if not problems else "FAIL",
                         problems="; ".join(problems)))
        if problems:
            bad.append(rows[-1])

    # summary
    summary = dict(
        total=len(slugs),
        http_200=sum(1 for s in slugs if results[s]["status"] == 200),
        non_200=[s for s in slugs if results[s]["status"] != 200],
        no_title=[s for s in slugs if not results[s]["title"]],
        no_meta=[s for s in slugs if not results[s]["meta"]],
        no_h1=[s for s in slugs if not results[s]["h1"]],
        no_schema=[s for s in slugs if not results[s]["schema"]],
        bad_ld=[s for s in slugs if results[s]["ld_bad"]],
        title_short=[s for s in slugs if 0 < len(results[s]["title"]) < 15],
        title_long=[s for s in slugs if len(results[s]["title"]) > 70],
        meta_short=[s for s in slugs if 0 < len(results[s]["meta"]) < 50],
        meta_long=[s for s in slugs if len(results[s]["meta"]) > 180],
        disk_html=len(disk),
        missing_from_index=missing_from_index,
        index_missing_disk=extra_in_index,
        schema_types={},
    )
    for s in slugs:
        for t in results[s]["schema"]:
            summary["schema_types"][t] = summary["schema_types"].get(t, 0) + 1

    # also check live search-index.json vs content copy
    st, body, err = fetch("search-index.json")
    live_si = None
    if body:
        try:
            live_si = json.loads(body)
        except Exception:
            live_si = "INVALID JSON"

    with open(os.path.join(OUT, "audit.csv"), "w", encoding="utf-8", newline="") as f:
        import csv
        w = csv.DictWriter(f, fieldnames=["slug", "status", "status_ok", "problems", "title", "h1", "meta", "schema"])
        w.writeheader()
        w.writerows(rows)

    with open(os.path.join(OUT, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(json.dumps(summary, indent=2))
    print("live search-index:", st, "bytes", len(body or ""), "parsed:", type(live_si).__name__,
          (len(live_si.get("pages", [])) if isinstance(live_si, dict) else ""))
    print("elapsed", round(time.time() - t0, 1), "s")


class ThreadPoolExecutor_(object):
    def __init__(self, *a, **k):
        pass
    def __enter__(self):
        return self
    def __exit__(self, *a):
        return False


if __name__ == "__main__":
    main()
