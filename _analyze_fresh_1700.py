import csv, json, os, re
from collections import Counter, defaultdict

BASE = "https://5cd66aa1.knox-demand.pages.dev"
CSV = "_audit_5cd66aa1_fresh_20261206.csv"

rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
print("ROWS", len(rows))
print("HTTP", Counter(r["http"] for r in rows))
print("STATUS OK", sum(1 for r in rows if r["status"] == "OK"), "ISSUES", sum(1 for r in rows if r["status"] != "OK"))
print("NOINDEX HEADER", sum(1 for r in rows if "noindex" in (r["x_robots"] or "").lower()))
print("NO TITLE", sum(1 for r in rows if not r["title"]))
print("NO META", sum(1 for r in rows if not r["meta"]))
print("META >160", sum(1 for r in rows if r["meta_len"] and int(r["meta_len"]) > 160))
print("TITLE >60", sum(1 for r in rows if r["title_len"] and int(r["title_len"]) > 60))
print("H1 != 1", sum(1 for r in rows if r["h1_count"] != "1"))
print("LD VALID 0", sum(1 for r in rows if r["ld_valid"] in ("0", "")))
print("LD BAD >0", sum(1 for r in rows if r["ld_bad"] not in ("0", "")))
print("MALFORMED HOST", sum(1 for r in rows if "malformed" in (r["issues"] or "")))
print("SOFT404", sum(1 for r in rows if "soft 404" in (r["issues"] or "")))
print("NOT IN SI", sum(1 for r in rows if "not in search-index" in (r["issues"] or "")))
print("TITLE DIFF", sum(1 for r in rows if "title differs" in (r["issues"] or "")))
print("SCHEMA TYPES", Counter(r["ld_types"] for r in rows))
print()

# duplicate titles
by_title = defaultdict(list)
for r in rows:
    by_title[r["title"]].append(r["path"])
dups = {t: ps for t, ps in by_title.items() if len(ps) > 1}
print("DUPLICATE TITLE GROUPS", len(dups), "PAGES", sum(len(ps) for ps in dups.values()))
print("UNIQUE TITLES", len(by_title))
print("TOP GROUPS")
for t, ps in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:10]:
    print(f"  {len(ps):>3}  {t}  e.g. {ps[0]}")

print()
print("22 UNIQUE-PAGE CANDIDATES (titles appearing once)")
for t, ps in sorted(by_title.items()):
    if len(ps) == 1:
        r = next(x for x in rows if x["path"] == ps[0])
        print(f"  {r['path']:<48} | {r['title']} | meta={r['meta_len']} | ld={r['ld_valid']}/{r['ld_types']}")

print()
print("MISSING FROM INDEX (not in SI):")
for r in rows:
    if "not in search-index" in (r["issues"] or ""):
        print("  ", r["path"], "|", r["title"], "|", r["status"])

# Local file coverage
root_html = sorted(f for f in os.listdir(".") if f.endswith(".html"))
content_html = sorted(f for f in os.listdir("content") if f.endswith(".html")) if os.path.isdir("content") else []
print()
print("ROOT HTML FILES", len(root_html), "CONTENT HTML", len(content_html))

def norm(s):
    return s[:-5] if s.endswith(".html") else s

root_slugs = set(norm(f) for f in root_html)
content_slugs = set(norm(f) for f in content_html)
si_local = json.load(open("search-index.json", encoding="utf-8-sig"))
si_slugs = [p["slug"] for p in si_local["pages"]]
print("LOCAL SI", len(si_slugs), "UNIQUE", len(set(si_slugs)))

print("ROOT not in local SI:", len(root_slugs - set(si_slugs)))
print("CONTENT not in local SI:", len(content_slugs - set(si_slugs)))
print("CONTENT files:", sorted(content_slugs - set(si_slugs))[:30])
print("ROOT files:", sorted(root_slugs - set(si_slugs))[:60])

# page files in root that look like article pages (pageNN prefix)
page_files = [f for f in root_html if re.match(r"page\d+.*\.html$", f)]
print("ROOT pageNN files:", len(page_files))
print("ROOT pageNN not in SI:", len([f for f in page_files if norm(f) not in set(si_slugs)]))
print("ROOT pageNN missing SI sample:", sorted(norm(f) for f in page_files if norm(f) not in set(si_slugs))[:40])