import urllib.request, re

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "ignore")

for base, p in [
    ("https://5cd66aa1.knox-demand.pages.dev", "/page23_hvac-furnace-repair.html"),
    ("https://knox-demand.pages.dev", "/page23_hvac-furnace-repair.html"),
    ("https://knox-demand.pages.dev", "/page01-afford.html"),
]:
    try:
        h = get(base + p)
        print(base + p, "bytes", len(h))
        for token in ["5c8052c7", "5cd66aa1", "3cae537a", "49ac77ed", "a2d8cfc8", "e70725fe"]:
            if token in h:
                print("   contains", token, h.count(token))
        print("   canonical:", re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>', h)[:1])
        print("   xrobots? n/a")
    except Exception as e:
        print(base + p, "ERR", repr(e)[:100])
