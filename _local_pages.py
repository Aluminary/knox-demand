import re, os, html as ht

def stats(p):
    if not os.path.exists(p):
        return None
    h = open(p, encoding="utf-8", errors="ignore").read()
    h2 = re.sub(r"<script.*?</script>", " ", h, flags=re.S | re.I)
    h2 = re.sub(r"<style.*?</style>", " ", h2, flags=re.S | re.I)
    h2 = re.sub(r"<[^>]+>", " ", h2)
    t = re.sub(r"\s+", " ", ht.unescape(h2)).strip()
    title = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    return len(re.findall(r"\w+", t)), (title.group(1).strip() if title else "")

for p in ["page500-story-home-journey.html", "page501-story-home-fixes-planting.html", "page08-electrical.html", "page01-afford.html", "page23_hvac-furnace-repair.html"]:
    print(p, stats(p))