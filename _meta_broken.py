import csv, os, re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
no_meta = [r["slug"] for r in rows if not r["meta"]]
print("no-meta pages:", len(no_meta))

def get(path):
    req = urllib.request.Request(BASE + "/" + path, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")

for slug in no_meta:
    h = get(slug)
    # find description occurrence and the preceding 120 chars
    i = h.lower().find('name="description"')
    if i == -1:
        i = h.lower().find("name='description'")
    if i == -1:
        print(f"{slug}: NO description occurrence")
        continue
    pre = h[max(0, i-80):i]
    has_meta_open = '<meta' in pre.lower()
    # extract content attr
    m = re.search(r'name=["\']description["\'][^>]*>', h[i-20:], re.I | re.S)
    tag = m.group(0) if m else "??"
    print(f"{slug}: meta_open={has_meta_open} | tag_start={tag[:80]!r}")

print("\n--- page01 exact head ---")
h = get("page01-afford.html")
print(h[:1200])