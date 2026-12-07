import json, os, re, sys

D = r"C:/Users/Nathans first comput/knox/content"
files = [
    "page114_railing-railing-repair.html",
    "page262_carpet-carpet-repair.html",
    "page64_hvac-insulation-repair.html",
]
AI_WORDS = r"\b(leverage|robust|seamless|utilize|delve|moreover|furthermore|additionally|streamline|cutting-edge|groundbreaking)\b"
EM_DASH = "\u2014"

def is_blob(f):
    p = os.path.join(D, f)
    if not os.path.exists(p):
        return True
    return "not AI." in open(p, encoding="utf-8", errors="replace").read()

ok = True
for f in files:
    print("=" * 10, f)
    if not os.path.exists(os.path.join(D, f)):
        print("MISSING")
        ok = False
        continue
    t = open(os.path.join(D, f), encoding="utf-8").read()
    title = re.search(r"<title>(.*?)</title>", t, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', t).group(1)
    h1 = re.findall(r"<h1>(.*?)</h1>", t, re.S)
    schema = re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S).group(1)
    data = json.loads(schema)
    nfaq = len(data["mainEntity"])
    imgs = re.findall(r'<img src="([^"]+)"', t)
    img_ok = all(os.path.exists(os.path.join(D, i)) for i in imgs)
    rels = re.findall(r'<li><a href="([^"]+)">', t)
    rel_state = []
    for r in rels:
        if r == "browse.html":
            rel_state.append((r, "ok"))
        elif is_blob(r):
            rel_state.append((r, "BLOB"))
            ok = False
        elif not os.path.exists(os.path.join(D, r)):
            rel_state.append((r, "MISSING"))
            ok = False
        else:
            rel_state.append((r, "ok"))
    body = t.split("<main>", 1)[1]
    bad_ai = re.findall(AI_WORDS, body, re.I)
    em = body.count(EM_DASH)
    print("title", len(title), "desc", len(desc), "h1", len(h1), "faq", nfaq)
    print("imgs", imgs, "img_ok", img_ok)
    print("related", rel_state)
    print("ai_words", bad_ai, "em_dash", em, "notAI", "not AI." in t)
    if not (50 <= len(title) <= 60 and 150 <= len(desc) <= 160 and len(h1) == 1 and nfaq == 4 and img_ok and all(s == "ok" for _, s in rel_state) and not bad_ai and em == 0 and "not AI." not in t):
        ok = False
        print("*** PROBLEM")
print("ALL OK" if ok else "ISSUES FOUND")
sys.exit(0 if ok else 1)