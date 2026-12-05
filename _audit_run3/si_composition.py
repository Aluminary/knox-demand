import json, re
from collections import Counter, defaultdict
si = json.load(open("/tmp/si.json"))["pages"]
print("SI total:", len(si))
pat = Counter()
for p in si:
    s = p["slug"]
    if re.match(r"page\d+-", s): pat["hyphen"] += 1
    elif re.match(r"page\d+_", s): pat["underscore"] += 1
    else: pat["other"] += 1
print(pat)
print("other examples:", [p["slug"] for p in si if not re.match(r"page\d+[-_]", p["slug"])][:20])
print("underscore range:", min([p["slug"] for p in si if re.match(r"page\d+_", p["slug"])], default=None),
      max([p["slug"] for p in si if re.match(r"page\d+_", p["slug"])], default=None))
print("hyphen count range:", min([int(re.match(r"page(\d+)-", p["slug"]).group(1)) for p in si if re.match(r"page\d+-", p["slug"])], default=None),
      max([int(re.match(r"page(\d+)-", p["slug"]).group(1)) for p in si if re.match(r"page\d+-", p["slug"])], default=None))

# duplicate titles among SI
tc = Counter(p["title"].strip().lower() for p in si)
dups = {t: c for t, c in tc.items() if c > 1}
print("\ndup groups:", len(dups), "pages:", sum(dups.values()))
for t, c in sorted(dups.items(), key=lambda x: -x[1])[:40]:
    print(c, "|", t)
    # show a couple of slugs
    for p in si:
        if p["title"].strip().lower() == t:
            print("    ", p["slug"])
            break