import os, re, json

ROOT = "content"
HUB = re.compile(r"(home-repair-services|home-improvement|local-home-repairs|help-help|repair-service-repair|services-service|DIY-diy|fix-fix|maintenance-maintenance|handyman-handyman|contractor-contractor|walking-walking|home-repair-home-repair|home-home-repair|storage-storage|watch-watch|pest_control|pest-control|pool-pool|glasses)")

def text_of(t):
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    return re.sub(r"<[^>]+>", " ", t)

rows = []
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html"):
        continue
    if f in ("index.html", "browse.html", "search.html", "404.html"):
        continue
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    tm = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    title = re.sub(r"\s+", " ", tm.group(1)).strip() if tm else ""
    dm = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', t, re.I)
    if not dm:
        dm = re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*name=["\']description["\']', t, re.I)
    desc = dm.group(1) if dm else ""
    # body: between <main ...> and </main> if present, else strip nav/header/footer
    main = re.search(r"<main[^>]*>(.*)</main>", t, re.S | re.I)
    body = main.group(1) if main else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    bw = len(re.sub(r"\s+", " ", text_of(body)).split())
    rows.append((f, title, desc, bw))

print("pages:", len(rows))
print("title <50:", sum(1 for r in rows if len(r[1]) < 50))
print("title >60:", sum(1 for r in rows if len(r[1]) > 60))
print("desc <150:", sum(1 for r in rows if len(r[2]) < 150))
print("desc >160:", sum(1 for r in rows if len(r[2]) > 160))
print("body <550:", sum(1 for r in rows if r[3] < 550))
print("see more:", sum(1 for r in rows if "See more." in r[2]))
print("--- body<550 non-hub ---")
n = 0
for f, title, desc, bw in sorted(rows):
    if bw < 550 and not HUB.search(f):
        print(bw, f, "|", title[:80])
        n += 1
print("count:", n)