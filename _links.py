import urllib.request, re, json
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
url = BASE + "/"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    html = r.read(500000).decode("utf-8", "replace")

links = re.findall(r'href=["\']([^"\']+)["\']', html, re.I)
print("total hrefs:", len(links))
ext = [l for l in links if re.match(r"^https?://", l, re.I)]
internal = [l for l in links if not re.match(r"^https?://", l, re.I)]
print("external:", len(ext), "internal/relative:", len(internal))
print("\ntop internal targets:")
for l, c in Counter(internal).most_common(40):
    print(f"{c:4}  {l[:150]}")
print("\nsample external:", ext[:5])
print("\nscript srcs:", re.findall(r'<script[^>]+src=["\']([^"\']+)', html, re.I)[:10])
print("\ninline script count:", len(re.findall(r"<script(?![^>]*src)", html, re.I)))
