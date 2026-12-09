import re, os, html

def full_words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(re.sub(r"\s+", " ", txt)).strip()
    return len(txt.split())

browse = open("content/browse.html", encoding="utf-8", errors="ignore").read()
links = set(re.findall(r'href="(page[0-9][^"]*?\.html)"', browse))
print("browse page links", len(links))
thin = []
for f in sorted(links):
    p = os.path.join("content", f.split("?")[0].split("#")[0])
    if os.path.exists(p):
        w = full_words(p)
        if w < 550:
            thin.append((w, f))
print("thin browse targets", len(thin))
for w, f in sorted(thin):
    print(w, f)

# cards only? count <article or class card
print("card-ish", browse.count("class="))