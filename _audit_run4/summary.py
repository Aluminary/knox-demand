import csv, json, os, re, urllib.request, time
from collections import Counter

rows = list(csv.DictReader(open("_audit_run4/audit.csv", encoding="utf-8")))
print("pages:", len(rows))
print("http:", Counter(r["http"] for r in rows))
print("h1_count:", Counter(r["h1_count"] for r in rows))
print("ld_blocks:", Counter(r["ld_blocks"] for r in rows))
print("ld_valid:", Counter(r["ld_valid"] for r in rows))
print("ld_types:", Counter(r["ld_types"] for r in rows).most_common())
print("canon_count:", Counter(r["canon_count"] for r in rows))
print("robots meta:", Counter("yes" if r["robots"] else "no" for r in rows))
print("title<50:", sum(1 for r in rows if int(r["title_len"]) < 50),
      "50-60:", sum(1 for r in rows if 50 <= int(r["title_len"]) <= 60),
      ">60:", sum(1 for r in rows if int(r["title_len"]) > 60))
print("meta 0:", sum(1 for r in rows if r["meta_len"] == "0"),
      "<120:", sum(1 for r in rows if 0 < int(r["meta_len"]) < 120),
      "120-149:", sum(1 for r in rows if 120 <= int(r["meta_len"]) < 150),
      "150-160:", sum(1 for r in rows if 150 <= int(r["meta_len"]) <= 160),
      ">160:", sum(1 for r in rows if int(r["meta_len"]) > 160))

# duplicate titles: groups and pages
titles = {}
for r in rows:
    titles.setdefault(r["title"], []).append(r["page"])
dups = {t: p for t, p in titles.items() if len(p) > 1}
print("dup title groups:", len(dups), "pages in dup groups:", sum(len(v) for v in dups.values()))
print("distinct titles:", len(titles))
print("largest groups:", sorted(((len(v), k) for k, v in dups.items()), reverse=True)[:5])

# header sample + page23 stale check
BASE = "https://5cd66aa1.knox-demand.pages.dev"
def head(path):
    req = urllib.request.Request(BASE + path, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.geturl(), {k.lower(): v for k, v in r.headers.items()}

print("\nheader sample (20 pages):")
noindex = 0
sample = [r["page"] for r in rows[:20]]
for s in sample:
    st, final, h = head(s)
    nr = h.get("x-robots-tag", "")
    if "noindex" in nr.lower(): noindex += 1
print("noindex in sample:", noindex, "/", len(sample))

print("\npage23 live vs local:")
def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()
for f in ["page23_hvac-furnace-repair.html"]:
    try:
        live = get(f)
        local = open(os.path.join("content", f), "rb").read()
        lt = re.search(r"<title>(.*?)</title>", local.decode("utf-8", "replace"), re.S | re.I)
        lv = re.search(r"<title>(.*?)</title>", live.decode("utf-8", "replace"), re.S | re.I)
        ltext = len(re.sub(r"<[^>]+>", " ", local.decode("utf-8", "replace")))
        vtext = len(re.sub(r"<[^>]+>", " ", live.decode("utf-8", "replace")))
        print(" local title:", " ".join(lt.group(1).split())[:100] if lt else None, "text chars:", ltext)
        print(" live  title:", " ".join(lv.group(1).split())[:100] if lv else None, "text chars:", vtext)
    except Exception as e:
        print(f, "ERR", e)