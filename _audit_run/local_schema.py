import glob, re, os, collections

files = glob.glob("content/*.html")
print("local files:", len(files))
dbl = 0
img = 0
head = 0
date = 0
blocks = 0
for f in files:
    html = open(f, encoding="utf-8", errors="replace").read()
    for m in re.finditer(r'application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        import json as J
        try:
            o = J.loads(m.group(1))
        except Exception:
            continue
        if not isinstance(o, dict):
            continue
        blocks += 1
        s = J.dumps(o)
        if "https://https://" in s:
            dbl += 1
        if o.get("@type") == "Article":
            if o.get("image"): img += 1
            if o.get("headline"): head += 1
            if o.get("datePublished"): date += 1
print(f"\nlocal blocks: {blocks} | double-host: {dbl}")
print(f"local Article: img={img} headline={head} date={date}")

# sample local page19 schema
p = "content/page19-bed-bug-bites.html"
if os.path.exists(p):
    h = open(p, encoding="utf-8", errors="replace").read()
    for m in re.finditer(r'application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I):
        import json as J
        try:
            print("\nlocal page19 schema:", J.dumps(J.loads(m.group(1)), indent=1)[:900])
        except Exception as e:
            print("parse err", e)