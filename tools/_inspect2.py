import os, re, sys

ROOT = "content"

def body_words(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<main[^>]*>(.*)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())

if len(sys.argv) > 1 and sys.argv[1] == "files":
    for f in sys.argv[2:]:
        print(body_words(os.path.join(ROOT, f)), f)
    sys.exit()

browse = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
print("browse size", len(browse))
print("cards", len(re.findall(r'class="card"', browse)))
links = set(re.findall(r'href="(page[^"]+)"', browse))
print("unique page links", len(links))
print("has 284_phone", "page284_phone" in browse)
print("has 03", "page03" in browse)
print("has 182_washing", "page182_washing" in browse)

# count browse-listed pages under 550
thin = []
for f in sorted(links):
    f = f.split("?")[0]
    if not f.endswith(".html"):
        continue
    w = body_words(os.path.join(ROOT, f))
    if w < 550:
        thin.append((w, f))
print("browse pages under 550:", len(thin))
for w, f in sorted(thin)[:40]:
    print(w, f)