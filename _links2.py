import urllib.request, re
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for path in ["/page01-afford", "/page09-hvac-system", "/page100_appliances-appliance-repairs-near-me", "/search"]:
    print("\n=====", path)
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read(500000).decode("utf-8", "replace")
    links = re.findall(r'href=["\']([^"\']+)["\']', html, re.I)
    internal = [l for l in links if not re.match(r"^(https?://|#)", l, re.I)]
    print("hrefs:", len(links), "internal:", len(internal))
    for l, c in Counter(internal).most_common(30):
        print(f"{c:3}  {l[:140]}")
