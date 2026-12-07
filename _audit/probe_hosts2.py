import urllib.request, re

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "ignore")

h = get("https://5cd66aa1.knox-demand.pages.dev/")
print("5cd66aa1 home bytes:", len(h))
for token in ["5c8052c7", "5cd66aa1", "49ac77ed", "3cae537a", "noindex"]:
    print(" ", token, h.count(token))

a = get("https://knox-demand.pages.dev/robots.txt")
print("\napex robots bytes:", len(a))
print("  sitemap line:", [l for l in a.splitlines() if l.lower().startswith("sitemap")][:2])
s = get("https://knox-demand.pages.dev/sitemap.xml")
print("apex sitemap bytes:", len(s))
print("  3cae537a count:", s.count("3cae537a"), "5cd66aa1 count:", s.count("5cd66aa1"), "3cae count:", len(re.findall(r"3cae537a", s)))
print("  first loc:", re.findall(r"<loc>(.*?)</loc>", s)[:2])
