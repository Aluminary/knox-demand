import json, os, collections

os.chdir(r"C:\Users\Nathans first comput\knox")
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
bodies = collections.Counter(x.get("md5") for x in r)
dups = {h: n for h, n in bodies.items() if n > 1}
print("pages:", len(r), "unique body hashes:", len(bodies), "duplicate body groups:", len(dups))
print("pages in duplicate-body groups:", sum(dups.values()))
for h, n in sorted(dups.items(), key=lambda kv: -kv[1])[:10]:
    ex = [x["slug"] for x in r if x.get("md5") == h][:3]
    print(f"  {n:3d}  {ex}")

# og:url / canonical from rawcheck not stored; skip
print("\nstatus:", collections.Counter(x["status"] for x in r))
print("zero bytes:", sum(1 for x in r if not x.get("bytes")))
print("min/max bytes:", min(x["bytes"] for x in r), max(x["bytes"] for x in r))