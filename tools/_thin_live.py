"""Live thin pages: sitemap pages whose body is under 550 words."""
import os, re

ROOT = "content"
BASE = "https://knox-demand.pages.dev/"


def body_words(t):
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())


s = open("content/sitemap.xml", encoding="utf-8").read()
locs = [u.rstrip("/") for u in re.findall(r"<loc>(.*?)</loc>", s)]

live = []
for u in locs:
    if not u.endswith(".html"):
        continue
    f = os.path.basename(u)
    if f in ("404.html",):
        continue
    p = os.path.join(ROOT, f)
    if not os.path.exists(p):
        live.append(("MISSING", f, ""))
        continue
    t = open(p, encoding="utf-8").read()
    live.append((body_words(t), f, t[:0]))

rows = sorted([r for r in live if r[0] != "MISSING"])
thin = [r for r in rows if r[0] < 550]
print(f"sitemap html pages: {len(rows)}   thin<550: {len(thin)}   missing: {len([r for r in live if r[0]=='MISSING'])}")
print("\n--- thin live pages ---")
for w, f, _ in thin:
    print(f"{w:5d}  {f}")
print("\n--- near threshold (550-650) ---")
for w, f, _ in [r for r in rows if 550 <= r[0] < 650]:
    print(f"{w:5d}  {f}")