import json, os, re
from collections import Counter
ex = json.load(open("_audit_run3/results_extra.json"))
print("extra total:", len(ex))
for r in ex:
    if r["size"] != 7159:
        print("NOT HOMEPAGE COPY:", r["slug"], r["size"], r["title"])
print("\nfirst 30 extras:")
for r in ex[:30]:
    print(r["slug"], r["size"])
print("\npatterns:")
print(Counter("underscore" if "_" in r["slug"].replace(".html","") else "hyphen" for r in ex))
print("\nall non-page extras:")
for r in ex:
    if not re.match(r"page\d+", r["slug"]):
        print(r["slug"], r["size"])