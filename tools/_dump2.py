import os, re, sys

ROOT = "content"

def text_of(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    s = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def title(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

def inbound(f):
    name = "/" + f
    hits = []
    for g in os.listdir(ROOT):
        if not g.endswith(".html"):
            continue
        t = open(os.path.join(ROOT, g), encoding="utf-8", errors="ignore").read()
        if name in t:
            hits.append(g)
    return hits

for f in sys.argv[1:]:
    p = os.path.join(ROOT, f)
    print("=" * 80)
    print(f, "title:", title(p), "chars:", len(text_of(p)))
    print("INBOUND:", inbound(f)[:20], "count", len(inbound(f)))
    print(text_of(p)[:900])