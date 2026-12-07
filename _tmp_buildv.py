import hashlib, os, re, subprocess

live = open("_tmp_check/5cd66aa1_page01-afford.html", "rb").read()
print("live bytes", len(live), "md5", hashlib.md5(live).hexdigest())

def norm(b):
    t = b.decode("utf-8", "replace")
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    return re.sub(r"\s+", " ", t).strip()

nl = norm(live)
print("live norm len", len(nl))

cands = []
for d in [".", "content"]:
    for f in os.listdir(d):
        if f.endswith(".html"):
            p = os.path.join(d, f)
            try:
                b = open(p, "rb").read()
            except Exception:
                continue
            if norm(b) == nl:
                cands.append(p)
print("exact body matches:", cands[:20], "count", len(cands))

# also compare title
print("live title:", re.search(r"<title>(.*?)</title>", live.decode("utf-8","replace"), re.S|re.I).group(1).strip()[:100])
for f in ["content/page01-afford.html", "page01-afford.html"]:
    if os.path.exists(f):
        b = open(f, encoding="utf-8", errors="replace").read()
        print(f, "bytes", len(b), "title", re.search(r"<title>(.*?)</title>", b, re.S|re.I).group(1).strip()[:80])
        print("  has meta desc:", bool(re.search(r'name=["\']description["\']', b, re.I)))
        print("  ld blocks:", len(re.findall(r"application/ld\+json", b, re.I)))