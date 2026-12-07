import os, re, requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

def local(p):
    try:
        return open(p, encoding="utf-8", errors="ignore").read()
    except Exception:
        return ""

print("local content/index.html size:", os.path.getsize("content/index.html"))
print("local content/about.html size:", os.path.getsize("content/about.html"))
print("local content/glossary.html size:", os.path.getsize("content/glossary.html"))
print("local root index.html size:", os.path.getsize("index.html"))
print("local root about.html size:", os.path.getsize("about.html"))
for p in ["content/index.html", "content/about.html", "content/glossary.html", "content/privacy.html"]:
    h = local(p)
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    print(p, "| title:", (t.group(1).strip() if t else None)[:80], "| len", len(h))
    print("   has robots.txt?", os.path.exists(p.replace("index.html", "robots.txt")), "| sitemap?", os.path.exists(p.replace("index.html", "sitemap.xml")))

for f in ["content/robots.txt", "robots.txt", "content/sitemap.xml", "sitemap.xml"]:
    print(f, "exists:", os.path.exists(f), os.path.getsize(f) if os.path.exists(f) else "")

print("\n--- live /about.html vs /glossary.html byte compare ---")
r1 = requests.get(BASE + "/about.html", headers=UA, timeout=30).text
r2 = requests.get(BASE + "/glossary.html", headers=UA, timeout=30).text
r3 = requests.get(BASE + "/index.html", headers=UA, timeout=30).text
print("about==glossary:", r1 == r2, "about==index:", r1 == r3)

print("\n--- page01 meta ---")
h = requests.get(BASE + "/page01-afford", headers=UA, timeout=30).text
print(re.search(r"<meta[^>]*description[^>]*>", h, re.I).group(0) if re.search(r"<meta[^>]*description[^>]*>", h, re.I) else "NO META DESCRIPTION")
print("title tag:", re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip())
print("H1:", re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S)[:2])
print("ld blocks:", len(re.findall(r'application/ld\+json', h)))