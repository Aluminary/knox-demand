import csv, os, json, re

rows = list(csv.DictReader(open("_audit_5cd66aa1_20261206_final.csv", encoding="utf-8-sig")))
si = json.load(open("search-index.json", encoding="utf-8-sig"))["pages"]
si_slugs = {p["slug"] for p in si}

def slug_of(path):
    if path in ("/", "/index.html"):
        return "index.html"
    return path.lstrip("/")

print("TOTAL AUDITED", len(rows))
print("IN SEARCH INDEX", len(si_slugs))
print("OK", sum(1 for r in rows if r["status"] == "OK"))
print("PROBLEMS", sum(1 for r in rows if r["status"] != "OK"))

# content slugs on disk
disk = set()
for f in os.listdir("content"):
    if f.endswith(".html"):
        disk.add(f)
print("content html files", len(disk))
print("in content but NOT in SI:", sorted(disk - si_slugs))
print("in SI but NOT in content:", sorted(si_slugs - disk))

print("\n--- PROBLEM PAGES (indexed + unindexed) ---")
for r in rows:
    if r["status"] == "OK":
        continue
    slug = r["slug"] or ("index.html" if r["path"] == "/" else r["path"].lstrip("/"))
    meta = "yes" if r["meta_len"] else "MISSING"
    schema = f"{r['ld_valid']} valid" + (f" ({r['ld_types']})" if r["ld_types"] else "")
    h1 = f"{r['h1_count']}" + (f": {r['h1'][:50]}" if r["h1_count"] == 1 else "")
    print(f"{r['path']:<42} {r['http']} | {r['title'][:60]:<60} | H1:{h1:<55} | Meta:{meta}({r['meta_len']}) | Schema:{schema} | {r['status']}")

print("\n--- indexed pages with issues ---")
idx = [r for r in rows if r["status"] != "OK" and r["slug"] in si_slugs]
print("count", len(idx))
for r in idx:
    print(" ", r["path"], "|", r["status"])