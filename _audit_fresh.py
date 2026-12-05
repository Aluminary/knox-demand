import os, re, json, hashlib, urllib.request, urllib.error, concurrent.futures, time, csv
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
os.makedirs(OUT, exist_ok=True)


def fetch_bytes(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json;q=0.9,*/*;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        try:
            body = e.read()
        except Exception:
            body = b""
        return e.code, url, body
    except Exception as e:
        return None, url, repr(e).encode()


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title = []
        self.desc = None
        self.h1 = []
        self._h1 = None
        self.ld = []
        self._ld = None
        self.canonical = None
        self.lang = None
        self.meta_desc = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.meta_desc.append(a.get("content"))
        elif tag == "h1":
            self._h1 = []
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._ld = []
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical":
            self.canonical = a.get("href")
        elif tag == "html":
            self.lang = a.get("lang")

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h1":
            self.h1.append("".join(self._h1 or []))
            self._h1 = None
        elif tag == "script" and self._ld is not None:
            self.ld.append("".join(self._ld))
            self._ld = None

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
        if self._h1 is not None:
            self._h1.append(data)
        if self._ld is not None:
            self._ld.append(data)


def parse(html):
    p = P()
    try:
        p.feed(html)
    except Exception:
        pass
    title = re.sub(r"\s+", " ", "".join(p.title)).strip()
    h1s = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip() for h in p.h1]
    types = []
    bad = 0
    raw_blocks = []
    for b in p.ld:
        raw_blocks.append(b.strip())
        try:
            j = json.loads(b)
            if isinstance(j, dict):
                types.append(j.get("@type"))
            elif isinstance(j, list):
                for x in j:
                    if isinstance(x, dict):
                        types.append(x.get("@type"))
        except Exception:
            bad += 1
    # flatten @graph
    flat = []
    for b in raw_blocks:
        try:
            j = json.loads(b)
        except Exception:
            continue
        nodes = j if isinstance(j, list) else [j]
        for n in nodes:
            if isinstance(n, dict):
                if n.get("@graph"):
                    for g in n["@graph"]:
                        if isinstance(g, dict):
                            flat.append(g.get("@type"))
                else:
                    flat.append(n.get("@type"))
    return {
        "title": title,
        "h1_count": len(h1s),
        "h1": h1s[0] if h1s else "",
        "h1_all": " | ".join(h1s),
        "meta": p.meta_desc[0] if p.meta_desc else None,
        "meta_len": len(p.meta_desc[0]) if p.meta_desc and p.meta_desc[0] else 0,
        "ld_blocks": len(p.ld),
        "ld_bad": bad,
        "types": flat,
        "canonical": p.canonical,
    }


def audit_slug(slug):
    url = BASE + "/" + slug
    status, final, body = fetch_bytes(url)
    if isinstance(body, bytes):
        html = body.decode("utf-8", "replace")
    else:
        html = body.decode("utf-8", "replace") if isinstance(body, str) else ""
    d = parse(html)
    d.update(slug=slug, url=url, status=status, final=final)
    return d


def main():
    t0 = time.time()
    # live search-index
    status, final, body = fetch_bytes(BASE + "/search-index.json")
    live_si = None
    live_si_err = None
    try:
        live_si = json.loads(body.decode("utf-8", "replace"))
    except Exception as e:
        live_si_err = repr(e)
    print("live search-index:", status, "pages:", len(live_si.get("pages", [])) if live_si else live_si_err, "in", round(time.time()-t0,1), "s")

    local_si_path = "C:/Users/Nathans first comput/knox/content/search-index.json"
    local_si = json.load(open(local_si_path, encoding="utf-8"))
    local_slugs = [p["slug"] for p in local_si["pages"]]
    live_slugs = [p["slug"] for p in live_si.get("pages", [])] if live_si else []
    print("local si pages:", len(local_slugs), "live si pages:", len(live_slugs))
    print("local-only vs live:", len(set(local_slugs) - set(live_slugs)), sorted(set(local_slugs) - set(live_slugs))[:10])
    print("live-only vs local:", len(set(live_slugs) - set(local_slugs)), sorted(set(live_slugs) - set(local_slugs))[:10])

    # local html files not in local search index
    base = "C:/Users/Nathans first comput/knox/content"
    html_files = []
    for root, dirs, files in os.walk(base):
        for f in files:
            if f.endswith(".html"):
                html_files.append(os.path.relpath(os.path.join(root, f), base).replace("\\", "/"))
    html_files.sort()
    local_set = set(local_slugs)
    missing_from_si = sorted(set(html_files) - local_set)
    print("local html not in local SI:", len(missing_from_si))
    for m in missing_from_si:
        st, fin, bd = fetch_bytes(BASE + "/" + m)
        print("  ", m, "->", st, "len", len(bd))

    # audit all live slugs
    slugs = live_slugs or local_slugs
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
        for i, r in enumerate(ex.map(audit_slug, slugs)):
            results.append(r)
            if (i + 1) % 100 == 0:
                print("  progress", i + 1, "/", len(slugs), flush=True)

    # write
    fields = ["slug", "status", "title", "h1_count", "h1", "meta", "meta_len", "ld_blocks", "ld_bad", "types", "canonical", "final", "url"]
    with open(os.path.join(OUT, "audit.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in results:
            row = dict(r)
            row["types"] = ";".join(str(x) for x in r.get("types", []) if x)
            w.writerow(row)

    def ok(r):
        issues = []
        if r["status"] != 200:
            issues.append("HTTP %s" % r["status"])
        if not r["title"]:
            issues.append("no title")
        if r["h1_count"] != 1:
            issues.append("h1 x%d" % r["h1_count"])
        if not r["meta"]:
            issues.append("no meta")
        if r["ld_blocks"] == 0 or r["ld_bad"] > 0:
            issues.append("no valid jsonld")
        if not r["types"]:
            issues.append("no @type")
        return issues

    summary = {}
    for r in results:
        s = "OK" if not ok(r) else "ISSUES: " + "; ".join(ok(r))
        summary.setdefault(s, 0)
        summary[s] += 1
    print("\nTOTAL:", len(results))
    for k, v in sorted(summary.items(), key=lambda x: -x[1]):
        print(v, "|", k[:160])
    print("\nstatus:", {s: sum(1 for r in results if r["status"] == s) for s in sorted({r["status"] for r in results}, key=lambda x: str(x))})
    print("ld blocks dist:", {n: sum(1 for r in results if r["ld_blocks"] == n) for n in sorted({r["ld_blocks"] for r in results})})
    print("ld bad total:", sum(r["ld_bad"] for r in results))
    print("title len dist: min", min([len(r["title"]) for r in results if r["title"]], default=0), "max", max([len(r["title"]) for r in results if r["title"]], default=0))
    print("meta len dist: min", min([r["meta_len"] for r in results if r["meta_len"]], default=0), "max", max([r["meta_len"] for r in results if r["meta_len"]], default=0))
    print("h1 dist:", {n: sum(1 for r in results if r["h1_count"] == n) for n in sorted({r["h1_count"] for r in results})})
    print("elapsed:", round(time.time() - t0, 1), "s")


if __name__ == "__main__":
    main()