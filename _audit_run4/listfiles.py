import os, re, json

root = "content"
files = sorted(os.listdir(root))
htmls = [f for f in files if f.endswith(".html")]
print("content html:", len(htmls))
print("first 20:", htmls[:20])
print("last 20:", htmls[-20:])

pats = {}
for f in htmls:
    if re.match(r"^page\d+", f):
        key = "page*"
    elif re.match(r"^page\d+_", f):
        key = "page*_"
    else:
        key = f
    pats[key] = pats.get(key, 0) + 1
print(pats)

# non-page files
print("non-page:", [f for f in htmls if not re.match(r"^page\d+", f)])