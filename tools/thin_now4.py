import os, re, html

CONTENT = "content"

HUB = re.compile(r"(home-repair-services|home-improvement|local-home-repairs|help-help|repair-service-repair|services-service|DIY-diy|fix-fix|maintenance-maintenance|handyman-handyman|contractor-contractor|walking-walking|home-repair-home-repair|home-home-repair|storage-storage|watch-watch|pest_control|pest-control|pool-pool|glasses)")

def words(t):
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    return len(re.sub(r"<[^>]+>", " ", t).split())

rows = []
for f in sorted(os.listdir(CONTENT)):
    if not f.endswith(".html") or f in ("index.html", "browse.html", "glossary.html", "search.html"):
        continue
    t = open(os.path.join(CONTENT, f), encoding="utf-8").read()
    w = words(t)
    if w >= 550:
        continue
    h1 = re.search(r"<h1>(.*?)</h1>", t, re.S)
    h1 = re.sub(r"<[^>]+>", "", h1.group(1)) if h1 else "?"
    rows.append((w, f, h1.strip()[:70]))

print("under 550:", len(rows))
hubs = [r for r in rows if HUB.search(r[1])]
print("hub-like:", len(hubs), "non-hub:", len(rows) - len(hubs))
print("--- NON-HUB ---")
for w, f, h1 in sorted(rows):
    if HUB.search(f):
        continue
    print(w, f, "|", h1)