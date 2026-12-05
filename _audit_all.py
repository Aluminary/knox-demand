import urllib.request, json, re, os, csv, sys, time
from html.parser import HTMLParser
from collections import deque
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_run2"
os.makedirs(OUT, exist_ok=True)

def get(path, timeout=25):
    url = BASE + "/" + path.lstrip("/")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode("utf-8", "replace"), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, "", url
    except Exception as e:
        return None, "", url

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False; self.title = []; self.h1 = []; self._h1 = None
        self.desc = None; self.ld = []; self._ld = None; self.links = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_title = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description": self.desc = a.get("content")
        elif tag == "h1": self._h1 = []
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical": self.can = a.get("href")
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json": self._ld = []
        elif tag == "a" and a.get("href"):
            h = a["href"]
            if h.startswith(("http://", "https://")) and BASE not in h:
                return
            self.links.append(h)
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        elif tag == "h1": self.h1.append("".join(self._h1 or [])); self._h1 = None
        elif tag == "script" and self._ld is not None: self.ld.append("".join(self._ld)); self._ld = None
    def handle_data(self, data):
        if self.in_title: self.title.append(data)
        if self._h1 is not None: self._h1.append(data)
        if self._ld is not None: self._ld.append(data)

def analyze(path, status, html):
    out = dict(slug=path, status=status, title="", h1_count=0, h1="", meta="", meta_len=0,
               ld_blocks=0, ld_valid=0, ld_bad=0, types=[], urlbug=False, canonical="")
    if not html:
        return out
    p = P(); p.feed(html)
    out["title"] = re.sub(r"\s+", " ", "".join(p.title)).strip()
    out["h1_count"] = len(p.h1)
    out["h1"] = re.sub(r"\s+", " ", "".join(p.h1)).strip()[:200]
    out["meta"] = p.desc or ""
    out["meta_len"] = len(out["meta"])
    out["canonical"] = getattr(p, "can", "") or ""
    for b in p.ld:
        out["ld_blocks"] += 1
        if "https://https://" in b or ".knox-demand.pages.dev.knox-demand.pages.dev" in b:
            out["urlbug"] = True
        try:
            j = json.loads(b); out["ld_valid"] += 1
            if isinstance(j, dict):
                t = j.get("@type")
                out["types"].append(t if isinstance(t, str) else (t[0] if isinstance(t, list) and t else str(t)))
        except Exception:
            out["ld_bad"] += 1
    return out

def norm_link(h):
    if h.startswith("mailto:") or h.startswith("tel:") or h.startswith("#"): return None
    if h.startswith("http"):
        if BASE not in h: return None
        h = h.split(BASE, 1)[1]
    h = h.split("?")[0].split("#")[0]
    if h == "": h = "index.html"
    if not h.endswith(".html"):
        # allow directories only if index.html exists; skip
        return None
    return h

def crawl(seeds, limit=900):
    seen = set(seeds)
    q = deque(seeds)
    pages = {}
    while q and len(seen) < limit:
        batch = []
        while q and len(batch) < 24:
            batch.append(q.popleft())
        with ThreadPoolExecutor(max_workers=12) as ex:
            futs = {ex.submit(get, s): s for s in batch}
            for f in as_completed(futs):
                s = futs[f]
                try:
                    st, html, final = f.result()
                except Exception:
                    st, html, final = None, "", s
                pages[s] = analyze(s, st, html)
                if not html: continue
                for l in re.findall(r'href="([^"]*)"', html, re.I):
                    n = norm_link(l)
                    if n and n not in seen:
                        seen.add(n); q.append(n)
    return pages

if __name__ == "__main__":
    idx = json.load(open("search-index.json", encoding="utf-8"))["pages"]
    seeds = {p["slug"] for p in idx} | {"index.html", "search.html", "about.html", "glossary.html"}
    print("seeds:", len(seeds), flush=True)
    pages = crawl(seeds)
    print("crawled:", len(pages), flush=True)
    rows = list(pages.values())
    # extra check for linked-but-not-seeded pages (crawl already did)
    with open(OUT + "/audit.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["slug", "status", "title", "h1_count", "h1", "meta", "meta_len",
                                         "ld_blocks", "ld_valid", "ld_bad", "types", "urlbug", "canonical"])
        w.writeheader()
        for r in sorted(rows, key=lambda x: x["slug"]):
            w.writerow({**r, "types": "|".join(map(str, r["types"]))})
    json.dump(rows, open(OUT + "/audit.json", "w"), indent=1)
    print("status:", {s: sum(1 for r in rows if r["status"] == s) for s in sorted({str(r["status"]) for r in rows})})
    print("title missing:", sum(1 for r in rows if not r["title"]))
    print("h1 != 1:", [(r["slug"], r["h1_count"]) for r in rows if r["h1_count"] != 1][:20])
    print("meta missing:", [(r["slug"], r["meta_len"]) for r in rows if not r["meta"]])
    print("ld bad:", [(r["slug"], r["ld_blocks"], r["ld_valid"], r["ld_bad"], r["urlbug"]) for r in rows if r["ld_bad"] or r["urlbug"]][:20])
    print("no ld at all:", [r["slug"] for r in rows if r["ld_blocks"] == 0][:20])
    print("titles:", len({r["title"] for r in rows}), "unique of", len(rows))