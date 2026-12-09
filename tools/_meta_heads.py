import os, re

ROOT = "content"
files = [
    "page04-hvac-filter.html",
    "page12-pests.html",
    "page19-garden-bed.html",
    "page33_hvac-duct-repair.html",
    "page42_hvac-hvac-maintenance.html",
    "page60_hvac-security-system.html",
]

for f in files:
    t = open(os.path.join(ROOT, f), encoding="utf-8").read()
    print("=" * 60)
    print(f)
    for m in re.finditer(r"<meta[^>]*(?:name|property)=(?:\"description\"|'description'|property=\"og:description\"|'og:description')[^>]*>", t, re.I):
        print(m.group(0)[:400])