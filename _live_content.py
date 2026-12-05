import re, urllib.request, html as ht

def get(path):
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/" + path, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")

def visible_words(h):
    h = re.sub(r"<script.*?</script>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<[^>]+>", " ", h)
    h = ht.unescape(h)
    return len(re.findall(r"\w+", h))

for p in ["page23_hvac-furnace-repair.html", "page25_hvac-boiler-repair.html", "page27_hvac-ac-repair.html", "page03-leaky-faucet.html"]:
    h = get(p)
    print(p, "title:", re.search(r"<title>(.*?)</title>", h, re.S | re.I).group(1).strip()[:70])
    print("   visible words:", visible_words(h), "| jsonld blocks:", len(re.findall(r"application/ld\+json", h)))
    print("   h1:", re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)[:1])

# similarity between page23 and page25 visible text
import difflib
def text(p):
    h = get(p)
    h = re.sub(r"<script.*?</script>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", ht.unescape(h)).strip()
a, b = text("page23_hvac-furnace-repair.html"), text("page25_hvac-boiler-repair.html")
print("\npage23 vs page25 similarity:", round(difflib.SequenceMatcher(None, a[:2000], b[:2000]).ratio(), 3))
print("page23 len", len(a), "page25 len", len(b))
print("sample23:", a[:300])
print("sample25:", b[:300])