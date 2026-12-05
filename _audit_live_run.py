import urllib.request, urllib.error, re, os, json, csv, concurrent.futures as cf
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
HOME_TITLE = "Knox Demand | Every Homeowner Question, Answered"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.read()
    except Exception as e:
        return "ERR", "", str(e).encode()[:120]

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def parse(b):
    s = b.decode("utf-8", "replace")
    t = re.search(r"<title[^>]*>(.*?)</title>", s, re.S|re.I)
    title = clean(t.group(1)) if t else ""
    md = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', s, re.S|re.I)
    meta = clean(md.group(1)) if md else ""
    h1 = [clean(re.sub(r"<[^>]+>", "", x)) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", s, re.S|re.I)]
    lds = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', s, re.S|re.I)
    types = []
    for block in lds:
        try:
            d = json.loads(block.strip())
            if isinstance(d, dict):
                types.append(d.get("@type", "?"))
            elif isinstance(d, list):
                for x in d:
                    if isinstance(x, dict): types.append(x.get("@type", "?"))
        except Exception:
            types.append("INVALID_JSON")
    og_type = len(re.findall(r'<meta[^>]+property=["\']og:type["\'][^>]*>', s, re.I))
    return dict(title=title, title_len=len(title), meta=meta, meta_len=len(meta), h1=h1,
                h1_count=len(h1), schema_types=types, schema_count=len(lds),
                og_type_dup=og_type > 1, meta_dup=len(re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', s, re.I)) > 1)

# local page list: root page*.html + core pages
pages = sorted([f for f in os.listdir('.') if re.match(r'^page\d+.*\.html$', f)])
core = [f for f in ["index.html", "about.html", "glossary.html", "search.html"] if os.path.exists(f)]
pages = core + pages
print("pages to audit:", len(pages))

def work(f):
    st, fin, b = get("/" + f)
    p = parse(b)
    p["path"] = f
    p["status"] = st
    p["final_url"] = fin.replace(BASE, "")
    p["bytes"] = len(b)
    p["fallback"] = (p["title"] == HOME_TITLE)
    p["si_slug"] = f
    return p

with cf.ThreadPoolExecutor(max_workers=32) as ex:
    results = list(ex.map(work, pages))

# search index
si = set()
try:
    si = set(x["slug"] for x in json.load(open("search-index.json"))["pages"])
except Exception as e:
    print("SI load error", e)

for r in results:
    r["si_present"] = r["si_slug"] in si

with open("_audit_live_final.json", "w") as fh:
    json.dump(results, fh, indent=1)

with open("_audit_live_final.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["path","status","final_url","title","title_len","h1_count","h1_text","meta_len","schema_types","schema_count","fallback","si_present","bytes"])
    for r in results:
        w.writerow([r["path"], r["status"], r["final_url"], r["title"], r["title_len"], r["h1_count"],
                   " | ".join(r["h1"])[:120], r["meta_len"], ";".join(map(str, r["schema_types"])),
                   r["schema_count"], r["fallback"], r["si_present"], r["bytes"]])

real = [r for r in results if not r["fallback"]]
fb = [r for r in results if r["fallback"]]
print(f"\nTOTAL {len(results)} real={len(real)} fallback_homepage={len(fb)}")
print("status:", Counter(str(r["status"]) for r in results))
print("title len <50:", sum(1 for r in real if 0 < r["title_len"] < 50))
print("title len 61-200:", sum(1 for r in real if r["title_len"] > 60))
print("meta len 150-160:", sum(1 for r in real if 150 <= r["meta_len"] <= 160))
print("meta missing/0:", sum(1 for r in real if r["meta_len"] == 0))
print("h1 count !=1:", sum(1 for r in real if r["h1_count"] != 1))
print("schema 0:", sum(1 for r in real if r["schema_count"] == 0))
print("schema invalid:", sum(1 for r in real if "INVALID_JSON" in r["schema_types"]))
print("og:type dup:", sum(1 for r in real if r["og_type_dup"]))
print("meta desc dup:", sum(1 for r in real if r["meta_dup"]))
print("not in SI (all pages):", sum(1 for r in results if not r["si_present"]))
print("real not in SI:", sum(1 for r in real if not r["si_present"]))
print("fallback in SI:", sum(1 for r in fb if r["si_present"]))
print("\nFALLBACK pages (first 60):")
for r in fb[:60]:
    print(f"{r['path']:60} {r['status']} {r['final_url'][:40]:40} SI={r['si_present']}")
print("\nREAL pages with title != local title check skipped; sample real:")
for r in real[:5]:
    print(r["path"], r["title_len"], r["meta_len"], r["h1_count"], r["schema_types"])