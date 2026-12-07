#!/usr/bin/env python3
"""Full live SEO audit of Knox Demand (692 indexed pages)."""
import csv, hashlib, json, os, re, time
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import urllib.request, urllib.error

BASE = "https://5cd66aa1.knox-demand.pages.dev/"
ROOT = r"C:\Users\Nathans first comput\knox"
OUT = os.path.join(ROOT, "_audit_run5")
UA = {"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_t = False; self.t = []; self.desc = None
        self.h1 = []; self._h = False
        self.ld = []; self._ld = None
        self.raw = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_t = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.desc = a.get("content")
        elif tag == "h1": self._h = True
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._ld = []

    def handle_endtag(self, tag):
        if tag == "title": self.in_t = False
        elif tag == "h1": self._h = False
        elif tag == "script" and self._ld is not None:
            self.ld.append("".join(self._ld)); self._ld = None

    def handle_data(self, data):
        if self.in_t: self.t.append(data)
        if self._h: self.h1.append(data)
        if self._ld is not None: self._ld.append(data)


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


def fetch(path):
    """path without leading slash; follows redirects, returns final url/body/status."""
    url = BASE + path
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.getcode(), r.read().decode("utf-8", "replace"), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, "", e.url
    except Exception as e:
        return None, "", str(e)


def analyze(body):
    p = P(); p.feed(body)
    title = norm("".join(p.t))
    h1 = norm("".join(p.h1))
    types, bad_json, bad_urls = [], 0, []
    for raw in p.ld:
        try:
            d = json.loads(raw)
        except Exception:
            bad_json += 1
            continue
        items = d if isinstance(d, list) else [d]
        for x in items:
            if isinstance(x, dict) and x.get("@type"):
                t = x["@type"]
                types.append(t if isinstance(t, str) else ",".join(t))
        for m in re.finditer(r'https?://[^\s"\\]+', json.dumps(d)):
            u = m.group(0)
            if u.count("://") > 1 or "https://https" in u:
                bad_urls.append(u[:120])
    return dict(title=title, desc=(p.desc or "").strip(), h1=h1,
                types=types, bad_json=bad_json, bad_urls=bad_urls,
                breadcrumb="BreadcrumbList" in body, faq="FAQPage" in body)


def main():
    idx = json.load(open(os.path.join(ROOT, "content", "search-index.json"), encoding="utf-8"))
    pages = idx["pages"]
    slugs = [p["slug"] for p in pages]
    # canonical extensionless URL used live (.html 308s to it)
    canon = [re.sub(r"\.html$", "", s) for s in slugs]

    rows = []
    t0 = time.time()
    def work(slug, c):
        st, body, final = fetch(c)
        if body:
            a = analyze(body)
        else:
            a = dict(title="", desc="", h1="", types=[], bad_json=0, bad_urls=[], breadcrumb=False, faq=False)
        # local hash compare
        local = os.path.join(ROOT, "content", slug)
        local_hash = hashlib.md5(open(local, "rb").read()).hexdigest() if os.path.exists(local) else None
        live_hash = hashlib.md5(body.encode("utf-8")).hexdigest() if body else None
        rows.append(dict(slug=slug, canonical=c, status=st, final=final.replace(BASE, ""),
                         title=a["title"], meta=a["desc"], h1=a["h1"],
                         schema=";".join(a["types"]), breadcrumb=a["breadcrumb"],
                         bad_json=a["bad_json"], bad_urls=len(a["bad_urls"]),
                         stale=("yes" if local_hash and live_hash and local_hash != live_hash else
                                ("no" if local_hash and live_hash else "unknown"))))
        return rows[-1]

    with ThreadPoolExecutor(max_workers=16) as ex:
        for i, _ in enumerate(ex.map(lambda a: work(*a), zip(slugs, canon)), 1):
            if i % 100 == 0:
                print(f"{i}/{len(slugs)}", flush=True)

    # problems
    for r in rows:
        probs = []
        if r["status"] != 200: probs.append(f"HTTP {r['status']}")
        if not r["title"]: probs.append("no title")
        elif not (15 <= len(r["title"]) <= 70): probs.append(f"title {len(r['title'])}ch")
        if not r["meta"]: probs.append("no meta")
        elif not (50 <= len(r["meta"]) <= 180): probs.append(f"meta {len(r['meta'])}ch")
        if not r["h1"]: probs.append("no H1")
        if not r["schema"]: probs.append("no schema")
        if r["bad_json"]: probs.append(f"bad-json {r['bad_json']}")
        if r["bad_urls"]: probs.append(f"bad-url {r['bad_urls']}")
        if not r["breadcrumb"] and "Article" in r["schema"]: probs.append("no BreadcrumbList")
        if "FAQPage" in r["schema"] and "Article" not in r["schema"]: probs.append("FAQPage-only")
        r["problems"] = "; ".join(probs)
        r["status_ok"] = "OK" if not probs else "FAIL"

    with open(os.path.join(OUT, "audit_full.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    summary = dict(
        total=len(rows),
        http_200=sum(1 for r in rows if r["status"] == 200),
        non_200=[(r["slug"], r["status"]) for r in rows if r["status"] != 200],
        no_meta=[r["slug"] for r in rows if not r["meta"]],
        no_h1=[r["slug"] for r in rows if not r["h1"]],
        no_schema=[r["slug"] for r in rows if not r["schema"]],
        no_breadcrumb=[r["slug"] for r in rows if not r["breadcrumb"]],
        bad_json=sum(r["bad_json"] for r in rows),
        bad_url_pages=[r["slug"] for r in rows if r["bad_urls"]],
        stale=[r["slug"] for r in rows if r["stale"] == "yes"],
        stale_unknown=[r["slug"] for r in rows if r["stale"] == "unknown"],
        schema_types={},
    )
    for r in rows:
        for t in r["schema"].split(";"):
            if t:
                summary["schema_types"][t] = summary["schema_types"].get(t, 0) + 1
    summary["failures"] = [(r["slug"], r["status_ok"], r["problems"]) for r in rows if r["status_ok"] != "OK"]
    summary["title_dupe_count"] = sum(1 for r in rows if rows.count(r) > 0 and
                                     sum(1 for x in rows if x["title"] == r["title"] and x["title"]) > 1 and r["title"])
    with open(os.path.join(OUT, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("failures", "non_200", "no_meta", "no_h1", "no_schema", "no_breadcrumb", "bad_url_pages", "stale", "stale_unknown")}, indent=2))
    print("failures:", len(summary["failures"]))
    print("no_meta:", len(summary["no_meta"]), "no_h1:", len(summary["no_h1"]), "no_schema:", len(summary["no_schema"]))
    print("no_breadcrumb:", len(summary["no_breadcrumb"]), "bad_json:", summary["bad_json"], "bad_url_pages:", len(summary["bad_url_pages"]))
    print("stale:", len(summary["stale"]), "unknown:", len(summary["stale_unknown"]))
    print("elapsed", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
