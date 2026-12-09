import re, glob, os

def body_words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())

sm = open("content/sitemap.xml", encoding="utf-8").read()
urls = re.findall(r"<loc>([^<]+)</loc>", sm)
print("sample sitemap:", urls[:3])

thin = set()
for f in sorted(glob.glob("content/page*.html")):
    if body_words(f) < 550:
        thin.add(os.path.basename(f))

live = set()
for u in urls:
    p = u.split("knox-demand.pages.dev/")[-1]
    live.add(p)
    if p in thin:
        print("LIVE THIN", body_words("content/" + p) if os.path.exists("content/" + p) else "missing", p)

print("thin", len(thin), "live", len(live), "intersection", len(thin & live))
print("sample thin:", sorted(thin)[:3])