import csv, json, os, re, random, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return r.read().decode("utf-8", "ignore")
    except Exception:
        return ""

def meta_desc(html):
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    return m.group(1).strip() if m else ""

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r for r in rows if r["fallback"] != "True"]

missing_live = [r["path"] for r in real if len(r["desc"]) < 40]
print("live missing desc:", len(missing_live))
for p in missing_live:
    loc = open(p, encoding="utf-8", errors="ignore").read()
    print(f"  {p:55} local_desc_len={len(meta_desc(loc)):4} live_desc_len={len(meta_desc(get(BASE + '/' + p))):4}")

random.seed(7)
sample = random.sample(real, 60)
diffs = {"title": 0, "desc": 0}
for r in sample:
    p = r["path"]
    loc = open(p, encoding="utf-8", errors="ignore").read()
    lt = re.search(r"<title>(.*?)</title>", loc, re.S | re.I)
    ld = meta_desc(loc)
    live = get(BASE + "/" + p)
    lt2 = re.search(r"<title>(.*?)</title>", live, re.S | re.I)
    ld2 = meta_desc(live)
    if lt and lt2 and re.sub(r"\s+", " ", lt.group(1)).strip() != re.sub(r"\s+", " ", lt2.group(1)).strip():
        diffs["title"] += 1
        print("TITLE DIFF", p, "|", lt.group(1).strip()[:60], "=>", lt2.group(1).strip()[:60])
    if ld != ld2:
        diffs["desc"] += 1
print("sample diffs:", diffs, "of", len(sample))