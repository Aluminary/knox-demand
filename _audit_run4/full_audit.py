import urllib.request, urllib.error, json, re, os, csv, time, hashlib
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
OUT = "_audit_run4/audit.csv"
INDEX_URL = BASE + "/search-index.json"
HOST_OK = "Every Homeowner Question, Answered"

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
        self.canon_count = 0
        self.h2 = 0
        self.word_count = 0
        self._txt = []
    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.in_h1 = True
        elif tag == "h2":
            self.h2 += 1
        elif tag == "meta":
            n = (a.get("name") or "").lower()
            if n == "description" and self.meta_desc is None:
                self.meta_desc = a.get("content", "")
            if n == "robots" and self.meta_robots is None:
                self.meta_robots = a.get("content", "")
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical":
            self.canon_count += 1
            if self.canonical is None:
                self.canonical = a.get("href", "")
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.in_ld = True
            self.ld_buf = []
        elif tag == "body":
            pass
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

def parse_html(body):
    p = P()
    try:
        p.feed(body.decode("utf-8", "replace"))
    except Exception:
        pass
    title = " ".join("".join(p.title).split())
    h1 = " ".join("".join(p.h1).split())
    return {
        "title": title,
        "h1": h1,
        "h1_count": len(p.h1),
        "meta": p.meta_desc or "",
        "meta_len": len(p.meta_desc or ""),
        "ld": p.ld,
        "canonical": p.canonical,
        "canon_count": p.canon_count,
        "robots": p.meta_robots or "",
        "h2": p.h2,
    }

def fetch(path, tries=3):
    url = BASE + "/" + path.lstrip("/")
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"})
            with urllib.request.urlopen(req, timeout=25) as r:
                body = r.read()
                return {
                    "http": r.status,
                    "final": r.geturl(),
                    "bytes": len(body),
                    "body": body,
                    "err": "",
                }
        except Exception as e:
            last = e
            time.sleep(1.0 + i)
    return {"http": "ERR", "final": "", "bytes": 0, "body": b"", "err": str(last)}

def norm(slug):
    s = slug.strip()
    if s in ("index.html", "/"):
        return "index.html"
    if not s.endswith(".html"):
        s += ".html"
    return s

# --- load search index
si_resp = fetch("search-index.json")
si = json.loads(si_resp["body"])
idx = si["pages"] if isinstance(si, dict) and "pages" in si else si
index_slugs = [norm(p.get("slug", "")) for p in idx]
index_map = {}
for p in idx:
    index_map[norm(p.get("slug", ""))] = p
print("index entries:", len(index_slugs), "unique:", len(set(index_slugs)))

# --- local source pages as completeness reference
local = set()
for f in os.listdir("content"):
    if f.endswith(".html") and re.match(r"^page\d+|^(index|about|privacy|search|browse|glossary)\.html$", f):
        local.add(f)
print("local real pages:", len(local))
local_only = sorted(local - set(index_slugs))
print("local pages missing from index:", len(local_only), local_only[:20])
index_only = sorted(set(index_slugs) - local)
print("index slugs not local:", len(index_only), index_only[:20])

# --- crawl index pages
rows = []
def work(slug):
    r = fetch(slug)
    info = parse_html(r["body"]) if r["body"] else {"title": "", "h1": "", "h1_count": 0, "meta": "", "meta_len": 0, "ld": [], "canonical": "", "canon_count": 0, "robots": "", "h2": 0}
    types = []
    ld_valid = 0
    for raw in info["ld"]:
        try:
            obj = json.loads(raw)
            ld_valid += 1
            if isinstance(obj, dict) and "@type" in obj:
                t = obj["@type"]
                types.append(t if isinstance(t, str) else ",".join(t))
            elif isinstance(obj, list):
                for o in obj:
                    if isinstance(o, dict) and "@type" in o:
                        tt = o["@type"]
                        types.append(tt if isinstance(tt, str) else ",".join(tt))
        except Exception:
            pass
    bodytxt = r["body"][:200000].decode("utf-8", "replace")
    soft = ""
    if r["http"] == 200 and r["bytes"] and r["bytes"] < 3000 and info["h1_count"] == 0:
        soft = "tiny-no-h1"
    if HOST_OK in info["title"] and r["bytes"] > 7000 and slug not in ("index.html",):
        soft = "HOMEPAGE-FALLBACK"
    if re.search(r"page not found|not found|404", info["title"], re.I) and info["h1_count"] == 0:
        soft = "not-found-title"
    if r["http"] != 200:
        soft = "http-" + str(r["http"])
    if r["err"]:
        soft = "ERR"
    return {
        "page": slug,
        "url": BASE + "/" + slug,
        "http": r["http"],
        "bytes": r["bytes"],
        "title": info["title"],
        "title_len": len(info["title"]),
        "h1": info["h1"][:160],
        "h1_count": info["h1_count"],
        "meta": info["meta"],
        "meta_len": info["meta_len"],
        "ld_blocks": len(info["ld"]),
        "ld_valid": ld_valid,
        "ld_types": ";".join(dict.fromkeys(types)),
        "canonical": info["canonical"],
        "canon_count": info["canon_count"],
        "robots": info["robots"],
        "soft": soft,
        "err": r["err"][:120],
    }

slugs = sorted(set(index_slugs))
print("crawling", len(slugs))
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(work, s): s for s in slugs}
    for i, f in enumerate(as_completed(futs), 1):
        rows.append(f.result())
        if i % 100 == 0:
            print("  done", i, "/", len(slugs), flush=True)

rows.sort(key=lambda r: r["page"])
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print("wrote", OUT, len(rows))