import json, os, re, collections

os.chdir(r"C:\Users\Nathans first comput\knox")
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
titles = collections.Counter(x["title"] for x in r)
dup = [x for x in r if titles[x["title"]] > 1]
uniq = [x for x in r if titles[x["title"]] == 1]

def bucket(s):
    m = re.match(r"page(\d+)", s)
    if not m:
        return "other"
    n = int(m.group(1))
    if n < 100:
        return "01-99"
    if n < 500:
        return "100-499"
    return "500+"

print("total", len(r))
print("dup pages", len(dup), "unique pages", len(uniq))
print("dup by bucket", collections.Counter(bucket(x["slug"]) for x in dup))
print("unique by bucket", collections.Counter(bucket(x["slug"]) for x in uniq))
print("\nunique-title pages:")
for x in sorted(uniq, key=lambda y: y["slug"]):
    print(" ", x["slug"], "|", x["title"][:100])

print("\ngeneric template titles (contain '— Knox Demand Guide'):", sum(1 for x in r if "— Knox Demand Guide" in x["title"]))
print("pages with title ending '— Knox Demand':", sum(1 for x in r if x["title"].endswith("— Knox Demand")))
print("pages with '| Knox Demand' in title:", sum(1 for x in r if "| Knox Demand" in x["title"]))