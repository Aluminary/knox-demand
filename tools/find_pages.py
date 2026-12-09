import json, os, re, sys

root = "content"
idx = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
srcs = {l.split()[0].lstrip("/") for l in open(os.path.join(root, "_redirects"), encoding="utf-8") if l.strip() and not l.startswith("#")}
kw = sys.argv[1].lower() if len(sys.argv) > 1 else ""
for p in idx["pages"]:
    if p.get("slug") in srcs:
        continue
    f = p.get("slug", "")
    if not os.path.exists(os.path.join(root, f)):
        continue
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    body = re.sub(r"<[^>]+>", " ", body)
    words = len(re.findall(r"[A-Za-z0-9']+", body))
    hay = (f + " " + p.get("title", "")).lower()
    if kw and kw not in hay:
        continue
    print(f"{words:5d}  {p.get('title','')[:95]}")
    print(f"      {f}")