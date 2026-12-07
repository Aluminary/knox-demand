import csv, json
from collections import Counter, defaultdict

rows = list(csv.DictReader(open("_audit_5cd66aa1_20261205_final.csv", encoding="utf-8-sig")))
print("rows:", len(rows))

# schema block counts and types
blocks = Counter()
types = Counter()
multi = []
no_org = []
no_bread = []
for r in rows:
    # schema string like "1/1 valid; FAQPage | Article"
    s = r["schema"]
    if " valid" in s:
        v, rest = s.split(" valid", 1)
        blocks[v] += 1
        if "|" in rest:
            for t in rest.split("; ", 1)[1].split(" | "):
                for x in t.split(", "):
                    types[x] += 1
        else:
            t = rest.strip("; ")
            if t:
                types[t] += 1
    else:
        blocks["0"] += 1
    if "FAQPage" not in s and "Article" not in s and "WebPage" not in s and "SearchPage" not in s:
        no_org.append(r["path"])
    if "Organization" not in s:
        no_org.append(r["path"])
    if "BreadcrumbList" not in s:
        no_bread.append(r["path"])
    if v != "1":
        multi.append((r["path"], v, s))

print("valid-block counts:", blocks)
print("top types:", types.most_common(15))
print("pages missing Organization:", len(no_org), no_org[:10])
print("pages missing BreadcrumbList:", len(no_bread), no_bread[:10])
print("pages with !=1 valid block:", multi[:10], "count", len(multi))

# lengths
tl = [int(r["title_len"]) for r in rows]
ml = [int(r["meta_len"]) for r in rows]
print("\ntitle len min/max/avg:", min(tl), max(tl), round(sum(tl)/len(tl), 1))
print("meta len min/max/avg:", min(ml), max(ml), round(sum(ml)/len(ml), 1))
print("title <50:", sum(1 for x in tl if x < 50), "50-60:", sum(1 for x in tl if 50 <= x <= 60), ">60:", sum(1 for x in tl if x > 60))
print("meta 0:", sum(1 for x in ml if x == 0), "120-159:", sum(1 for x in ml if 120 <= x < 160), ">160:", sum(1 for x in ml if x > 160))

# duplicate meta groups
metas = Counter(r["meta"] for r in rows if r["meta"])
print("\nduplicate meta groups:", sum(1 for n in metas.values() if n > 1), "pages involved:", sum(n for n in metas.values() if n > 1))