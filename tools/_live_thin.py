import re, glob, os, json

# words per page using the same body count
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

# sitemap
sm = open("content/sitemap.xml", encoding="utf-8").read() if os.path.exists("content/sitemap.xml") else ""
urls = re.findall(r"<loc>([^<]+)</loc>", sm)
print("sitemap urls", len(urls))
base = "https://knox-demand.pages.dev/"
if not urls:
    base = None

# browse entries
browse = open("content/browse.html", encoding="utf-8").read()
browse_pages = set(re.findall(r"href=\"(page[0-9]+[^\"#]*?\.html)\"", browse))
print("browse pages", len(browse_pages))

# live proxy: sitemap + browse
live = set()
for u in urls:
    if base and u.startswith(base):
        live.add(u.replace(base, "").split("?")[0])
print("sitemap pages", len(live))

thin = []
for f in sorted(glob.glob("content/page*.html")):
    w = body_words(f)
    if w < 550:
        thin.append((w, os.path.basename(f)))

live_thin = [x for x in thin if x[1] in live]
print("thin total", len(thin), "thin in sitemap", len(live_thin))
for w, f in sorted(live_thin)[:30]:
    print(w, f)