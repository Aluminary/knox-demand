import csv, json, os, re
from collections import Counter, defaultdict

CSV = "_audit_5cd66aa1_fresh_20261206.csv"
rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
indexed = [r for r in rows if "not in search-index" not in (r["issues"] or "")]
extra = [r for r in rows if "not in search-index" in (r["issues"] or "")]
print("TOTAL", len(rows), "INDEXED", len(indexed), "EXTRA", len(extra))

def norm(s):
    return s[:-5] if s.endswith(".html") else s

# indexed pages only
by_title = defaultdict(list)
for r in indexed:
    by_title[r["title"]].append(r["path"])
dups = {t: ps for t, ps in by_title.items() if len(ps) > 1}
print("\nINDEXED:", len(indexed), "UNIQUE TITLES:", len(by_title))
print("DUP TITLE GROUPS (indexed):", len(dups), "DUP PAGES:", sum(len(v) for v in dups.values()))
for t, ps in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:8]:
    print(f"  {len(ps):>3}  {t}")

print("\nMETA (indexed): missing", sum(1 for r in indexed if not r["meta"]),
      "0-149", sum(1 for r in indexed if r["meta"] and int(r["meta_len"]) < 150),
      "150-160", sum(1 for r in indexed if r["meta"] and 150 <= int(r["meta_len"]) <= 160),
      ">160", sum(1 for r in indexed if r["meta"] and int(r["meta_len"]) > 160))
print("TITLE (indexed): <50", sum(1 for r in indexed if len(r["title"]) < 50),
      "50-60", sum(1 for r in indexed if 50 <= len(r["title"]) <= 60),
      ">60", sum(1 for r in indexed if len(r["title"]) > 60))
print("H1 != 1 (indexed):", [(r["path"], r["h1_count"]) for r in indexed if r["h1_count"] != "1"])
print("LD types (indexed):", Counter(r["ld_types"] for r in indexed))
print("Malformed host (indexed):", sum(1 for r in indexed if "malformed" in (r["issues"] or "")))
print("Title diff (indexed):", sum(1 for r in indexed if "title differs" in (r["issues"] or "")))
print("\nMissing meta indexed:", [r["path"] for r in indexed if not r["meta"]])
print("\nMalformed host indexed:", [r["path"] for r in indexed if "malformed" in (r["issues"] or "")])
print("\nTitle diff:", [(r["path"], r["title"]) for r in indexed if "title differs" in (r["issues"] or "")])
print("\nTitle >60:", [(r["path"], len(r["title"]), r["title"]) for r in indexed if len(r["title"]) > 60])

# file coverage
root_html = sorted(f for f in os.listdir(".") if f.endswith(".html"))
page_files = [f for f in root_html if re.match(r"page\d+.*\.html$", f)]
si_local = json.load(open("search-index.json", encoding="utf-8-sig"))
si_slugs = set(p["slug"] for p in si_local["pages"])
si_clean = set(norm(s) for s in si_slugs)
print("\nROOT pageNN files:", len(page_files))
print("pageNN in local SI:", sum(1 for f in page_files if norm(f) in si_clean))
print("pageNN NOT in local SI:", sum(1 for f in page_files if norm(f) not in si_clean))
print("pageNN not in SI sample:", sorted(f for f in page_files if norm(f) not in si_clean)[:20])
print("pageNN not in SI count by prefix:", Counter(re.match(r"page(\d+)", f).group(1) for f in page_files if norm(f) not in si_clean).most_common(10))

# content dir coverage
content_html = sorted(f for f in os.listdir("content") if f.endswith(".html"))
print("\nCONTENT HTML:", len(content_html))
print("CONTENT not in local SI:", sorted(f for f in content_html if norm(f) not in si_clean))