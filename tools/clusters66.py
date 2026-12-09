import os, re
from collections import defaultdict

root = "content"
pages = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f.startswith("page500"):
        continue
    raw = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    m = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    t = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    # rough word count from text
    txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    words = len(txt.split())
    slug = f[:-5]
    pages.append((f, words, t))

thin = {
    "page500-story-home-journey.html", "page35_hvac-thermostat-installation.html",
    "page302_chimney-chimney-repair.html", "page54_pool-pool-repair.html",
    "page264_mobile-mobile-repair.html", "page27_hvac-boiler-repair.html",
    "page31_hvac-heat-pump-repair.html", "page162_dryer-dryer-repair.html",
    "page202_oven-oven-repair.html", "page284_phone-phone-repair.html",
    "page40_hvac-ac-repair.html", "page56_hvac-water-heater-repair.html",
    "page160_footwear-footwear-repair-services.html", "page242_toilet-toilet-repair.html",
    "page222_sink-sink-repair.html",
}
byname = {f: (w, t) for f, w, t in pages}
for f in sorted(thin):
    w, t = byname.get(f, ("?", "?"))
    # other pages sharing a distinctive token from the slug
    toks = [x for x in re.split(r"[^a-z0-9]+", f[:-5].lower()) if len(x) > 4 and x not in ("how", "repair", "complete", "guide", "homeowners", "knoxville", "hvac", "mobile")]
    sibs = []
    for g, gw, gt in pages:
        if g == f:
            continue
        gt2 = gt.lower()
        hits = sum(1 for x in toks if x in gt2)
        if hits >= 2:
            sibs.append((gw, g, gt[:60]))
    print(f"{f} [{w}] {t[:70]}")
    for gw, g, gt in sorted(sibs, reverse=True)[:4]:
        print(f"    sibling {gw:5d} {g} | {gt}")
    print()
