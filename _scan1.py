import urllib.request, re, os, json, concurrent.futures as cf

BASE = "https://5cd66aa1.knox-demand.pages.dev"
HOME_TITLE = "Knox Demand | Every Homeowner Question, Answered"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 audit"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read()
            return r.status, r.geturl(), b
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.read()
    except Exception as e:
        return "ERR", "", str(e).encode()[:200]

def title_of(b):
    s = b.decode("utf-8", "replace")
    m = re.search(r"<title[^>]*>(.*?)</title>", s, re.S|re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else "NO TITLE"

pages = [f for f in os.listdir('.') if re.match(r'^page\d+', f) and f.endswith('.html')]
print("local page*.html:", len(pages))
# numeric sort by leading number
def key(f):
    m = re.match(r'page(\d+)', f)
    return (int(m.group(1)) if m else 9999, f)
pages.sort(key=key)

# scan first 200 numerically distinct page numbers
nums = sorted({int(re.match(r'page(\d+)', f).group(1)) for f in pages})
print("numbers:", nums[:5], "...", nums[-5:], "count:", len(nums))
todo = [f for f in pages if int(re.match(r'page(\d+)', f).group(1)) <= 200]
print("scanning:", len(todo))

def work(f):
    st, fin, b = get("/" + f)
    return f, st, fin.replace(BASE, ""), title_of(b)[:80], len(b)

with cf.ThreadPoolExecutor(max_workers=24) as ex:
    res = list(ex.map(work, todo))

real = [r for r in res if r[3] not in (HOME_TITLE, "NO TITLE") and r[1] != "ERR"]
hom = [r for r in res if r[3] == HOME_TITLE]
print(f"\nresult: real={len(real)} homepage_fallback={len(hom)} other={len(res)-len(real)-len(hom)}")
print("\nREAL pages (first 40):")
for r in real[:40]:
    print(f"{r[0]:55} {r[1]} {r[2]:45} {r[3]}")
print("\nFirst 20 fallback:")
for r in hom[:20]:
    print(f"{r[0]:55} {r[1]} {r[2]:45} {r[3]}")
print("\nNon-homepage non-real (sample):")
for r in res:
    if r not in real and r not in hom:
        print(r)