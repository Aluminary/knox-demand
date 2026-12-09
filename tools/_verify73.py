import json, os, re, html

browse = open("content/browse.html", encoding="utf-8").read()
title = re.search(r"<title>(.*?)</title>", browse, re.S).group(1).strip()
desc = re.search(r'<meta name="description" content="([^"]*)"', browse).group(1)
print("title len", len(title), "| desc len", len(desc))
print("canonical", 'rel="canonical"' in browse, "og url", 'property="og:url"' in browse)

blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', browse, re.S)
print("jsonld blocks", len(blocks))
for b in blocks:
    data = json.loads(b)
    types = [e.get("@type") for e in data.get("@graph", [])]
    print("  ", types)

cards = re.findall(r'class="card" href="([^"]+)"', browse)
print("cards", len(cards))

def words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(html.unescape(re.sub(r"\s+", " ", t)).split())

thin = []
missing = []
for c in cards:
    if not os.path.exists("content/" + c):
        missing.append(c)
        continue
    if words("content/" + c) < 550:
        thin.append((words("content/" + c), c))
print("missing", len(missing), "thin", len(thin))
print("sample new pages in browse:", [c for c in cards if c in ("page11-lawn.html", "page36_hvac-furnace-repair.html", "page33_hvac-duct-repair.html")])

# descriptions of the three pages
for p in ("page11-lawn.html", "page36_hvac-furnace-repair.html", "page33_hvac-duct-repair.html"):
    t = open("content/" + p, encoding="utf-8").read()
    d = re.search(r'<meta content="([^"]*)" name="description"/>', t)
    print(p, "desc", len(d.group(1)) if d else None)