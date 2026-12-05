import urllib.request, re, html as ht

BASE = "https://5cd66aa1.knox-demand.pages.dev"
req = urllib.request.Request(BASE + "/", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    page = r.read(500000).decode("utf-8", "replace")

# visible text
body = re.search(r"<body[^>]*>(.*)</body>", page, re.S | re.I)
text = body.group(1) if body else page
text = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", text)
text = re.sub(r"<[^>]+>", "\n", text)
text = ht.unescape(text)
lines = [re.sub(r"\s+", " ", l).strip() for l in text.splitlines()]
lines = [l for l in lines if l]
print("VISIBLE TEXT (first 120 lines):")
for l in lines[:120]:
    print(" ", l[:200])

print("\nNAV/HEADING TEXT:")
for m in re.finditer(r"<nav[^>]*>(.*?)</nav>", page, re.S | re.I):
    print(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1)))[:1000])

print("\nINLINE SCRIPTS:")
for i, s in enumerate(re.findall(r"<script(?![^>]*src)[^>]*>(.*?)</script>", page, re.S | re.I)):
    print(f"--- script {i} ---")
    print(s[:3000])
