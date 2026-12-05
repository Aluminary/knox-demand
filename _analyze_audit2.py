import csv, json, re, collections

OUT = "C:/Users/Nathans first comput/knox/_audit_run2"
rows = list(csv.DictReader(open(OUT + "/audit.csv", encoding="utf-8")))

# --- urlbug samples: fetch JSON-LD text from live for a few pages
import urllib.request
BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0"}
def get(p):
    r = urllib.request.urlopen(urllib.request.Request(BASE + "/" + p, headers=UA), timeout=30)
    return r.read().decode("utf-8", "replace")

for slug in ["index.html", "page06-electrical.html", "about.html", "search.html"]:
    h = get(slug)
    blocks = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I)
    print("\n=====", slug, "blocks:", len(blocks))
    for b in blocks:
        try:
            j = json.loads(b)
        except Exception as e:
            print("  parse err", e); continue
        s = json.dumps(j)
        for m in re.finditer(r'https?://[^"\\ ]*', s):
            u = m.group(0)
            if "knox-demand.pages.dev" in u or "https://https" in u:
                print("  URL:", u[:220])
        print("  @type:", j.get("@type") if isinstance(j, dict) else type(j))

# --- meta length distribution
lens = collections.Counter()
for r in rows:
    n = int(r["meta_len"] or 0)
    if n == 0: lens["none"] += 1
    elif n < 120: lens["<120"] += 1
    elif n < 150: lens["120-149"] += 1
    elif n <= 160: lens["150-160"] += 1
    else: lens[">160"] += 1
print("\nmeta buckets:", dict(lens))

# --- duplicate titles
by_title = collections.defaultdict(list)
for r in rows:
    by_title[r["title"]].append(r["slug"])
dups = {t: s for t, s in by_title.items() if len(s) > 1}
print("\nduplicate title groups:", len(dups), "pages affected:", sum(len(v) for v in dups.values()))
for t, v in sorted(dups.items(), key=lambda x: -len(x[1]))[:10]:
    print(f"  [{len(v)}] {t[:80]} :: {v[:3]}")

# --- meta missing list
missing = [r["slug"] for r in rows if not r["meta"]]
print("\nmissing meta count:", len(missing))
print(missing)

# --- pages with multiple ld types
multi = [(r["slug"], r["types"]) for r in rows if r["types"].count("|") >= 1]
print("\nmulti-type pages:", len(multi), multi[:10])

# --- h1 equals title?
same = [r["slug"] for r in rows if r["h1"] and r["h1"] == r["title"]]
print("\nH1 == title:", len(same), same[:10])