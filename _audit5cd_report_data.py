import csv, json, os, urllib.request, hashlib

os.chdir(r"C:/Users/Nathans first comput/knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh.csv", encoding="utf-8-sig")))

print("Titles >=50 chars:")
for r in sorted(rows, key=lambda x: -len(x["title"]))[:10]:
    print(len(r["title"]), r["path"], "|", r["title"][:100])

print("\nMeta >=150 chars:")
for r in sorted(rows, key=lambda x: -int(x["meta_len"] or 0))[:10]:
    print(r["meta_len"], r["path"], "|", (r["meta"][:100] + "...") if len(r["meta"]) > 100 else r["meta"])

# live search-index vs local
req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/search-index.json",
                             headers={"User-Agent": "Mozilla/5.0"})
live_raw = urllib.request.urlopen(req, timeout=30).read()
local_raw = open("search-index.json", "rb").read()
print("\nlive SI bytes", len(live_raw), "local", len(local_raw), "identical", hashlib.md5(live_raw).hexdigest() == hashlib.md5(local_raw).hexdigest())
live = json.loads(live_raw.decode("utf-8-sig"))
local = json.loads(local_raw.decode("utf-8-sig"))
lp = {p["slug"] for p in (live["pages"] if isinstance(live, dict) else live)}
lcp = {p["slug"] for p in (local["pages"] if isinstance(local, dict) else local)}
print("live", len(lp), "local", len(lcp), "diff", lp ^ lcp)

# all live content pages vs live SI
content = set()
for f in os.listdir("content"):
    if f.endswith(".html"):
        content.add(f)
scratch = {"dummy_check.html", "live_home.html", "live_p01.html", "live_p03.html",
           "live_p19.html", "live_page01.html"}
real = content - scratch
print("content", len(content), "real", len(real))
print("real not in live SI:", sorted(real - lp))
print("live SI not in content:", sorted(lp - content))
