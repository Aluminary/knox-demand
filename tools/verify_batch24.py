import json, os, re, sys

D = r"C:/Users/Nathans first comput/knox/content"
files = [
    "page246_toilet-toilet-repair-tips.html",
    "page136_hearing-hearing-repair-guide.html",
    "page140_hearing-hearing-repair-services.html",
    "page156_footwear-footwear-repair-guide.html",
    "page158_footwear-footwear-repair-cost.html",
]

def blob(f):
    return "not AI." in open(os.path.join(D, f), encoding="utf-8", errors="replace").read()

def live(f):
    p = os.path.join(D, f)
    if not os.path.exists(p):
        return False, "missing"
    if blob(f):
        return False, "blob"
    return True, "ok"

ok = True
for f in files:
    t = open(os.path.join(D, f), encoding="utf-8").read()
    title = re.search(r"<title>(.*?)</title>", t, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', t).group(1)
    h1 = re.findall(r"<h1>(.*?)</h1>", t, re.S)
    schema = re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S).group(1)
    try:
        data = json.loads(schema)
        nfaq = len(data["mainEntity"])
    except Exception as e:
        nfaq = f"BAD JSON: {e}"
    imgs = re.findall(r'<img src="([^"]+)"', t)
    imgs_ok = all(os.path.exists(os.path.join(D, i)) for i in imgs)
    rels = re.findall(r'<li><a href="([^"]+)">', t)
    rel_state = []
    for r in rels:
        if r == "browse.html":
            rel_state.append((r, "ok"))
            continue
        # related links point to pageNNN files
        p = os.path.join(D, r)
        if not os.path.exists(p):
            rel_state.append((r, "MISSING"))
            ok = False
        else:
            rel_state.append((r, "blob" if blob(r) else "ok"))
    print(f)
    print("  title", len(title), "desc", len(desc), "h1", len(h1), "faq", nfaq)
    print("  imgs", imgs, "img_ok", imgs_ok)
    print("  related", rel_state)
    if not (50 <= len(title) <= 60 and 150 <= len(desc) <= 160 and len(h1) == 1 and nfaq == 4 and imgs_ok and all(s == "ok" for _, s in rel_state)):
        ok = False
        print("  *** PROBLEM")

print("ALL OK" if ok else "ISSUES FOUND")