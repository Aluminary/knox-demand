import json, re, urllib.request, hashlib
from collections import defaultdict
BASE = "https://5cd66aa1.knox-demand.pages.dev"
si = json.load(open("/tmp/si.json"))["pages"]
groups = defaultdict(list)
for p in si:
    groups[p["title"].strip().lower()].append(p["slug"])

target = "home hvac repair — knox demand guide"
slugs = groups[target]
print("group size:", len(slugs))
print(slugs[:10])

def text(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0 audit"})
    b = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    body = re.search(r"<body[^>]*>(.*)</body>", b, re.S | re.I)
    t = body.group(1) if body else b
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t, len(t), hashlib.md5(t.encode()).hexdigest()

seen = {}
for s in slugs[:12]:
    try:
        t, n, h = text(s)
        seen.setdefault(h, []).append((s, n))
        print(s, "chars", n, "hash", h[:8])
    except Exception as e:
        print(s, "ERR", e)
print("unique text hashes:", len(seen), "of", min(12, len(slugs)))
for h, items in seen.items():
    print("hash", h[:8], "pages", len(items), "chars", items[0][1])