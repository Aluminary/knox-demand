import re, json, xml.etree.ElementTree as ET
import requests
from bs4 import BeautifulSoup

BASE5 = "https://5cd66aa1.knox-demand.pages.dev"
BASEA = "https://knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"
H = {"User-Agent": UA}

def info(url):
    r = requests.get(url, timeout=30, headers=H, allow_redirects=True)
    soup = BeautifulSoup(r.text, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else ""
    meta = ""
    m = soup.find("meta", attrs={"name": "description"})
    if m and m.get("content"):
        meta = m["content"]
    h1 = soup.find("h1")
    h1 = h1.get_text(" ", strip=True) if h1 else ""
    return {"url": r.url, "http": r.status_code, "ct": r.headers.get("content-type", ""),
            "xrobots": r.headers.get("x-robots-tag", ""), "title": title, "meta": meta, "h1": h1,
            "bytes": len(r.text)}

print("=== APEX HOME ===")
a = info(BASEA + "/")
for k, v in a.items():
    print(f"  {k}: {v}")
print("\n=== 5CD HOME ===")
b = info(BASE5 + "/")
for k, v in b.items():
    print(f"  {k}: {v}")

print("\n=== APEX PAGES ===")
for p in ["/page01-afford", "/page23_hvac-furnace-repair", "/about", "/search", "/robots.txt", "/sitemap.xml"]:
    r = info(BASEA + p)
    print(f"\n{p}: http={r['http']} ct={r['ct']} xrobots={r['xrobots']!r}")
    print(f"  title={r['title'][:100]!r}")
    print(f"  meta={r['meta'][:120]!r}")
    print(f"  h1={r['h1'][:100]!r}")

print("\n=== APEX SITEMAP ===")
r = requests.get(BASEA + "/sitemap.xml", timeout=60, headers=H)
print("http", r.status_code, "ct", r.headers.get("content-type"), "bytes", len(r.text))
urls = re.findall(r"<loc>(.*?)</loc>", r.text)
print("urls:", len(urls))
print("sample:", urls[:5])
print("last:", urls[-5:])

print("\n=== APEX SEARCH-INDEX ===")
try:
    r2 = requests.get(BASEA + "/search-index.json", timeout=60, headers=H)
    print("http", r2.status_code, "ct", r2.headers.get("content-type"), "bytes", len(r2.text))
    d = r2.json()
    pages = d.get("pages", d) if isinstance(d, dict) else d
    print("pages:", len(pages), "unique:", len(set(p["slug"] for p in pages)))
    print("sample slugs:", [p["slug"] for p in pages[:5]])
except Exception as e:
    print("ERR", e)

print("\n=== COMPARE APEX SITEMAP VS 5CD SI ===")
si = json.loads(requests.get(BASE5 + "/search-index.json", timeout=60, headers=H).text)
si_slugs = set(p["slug"] for p in si["pages"])
apex_urls = set(u.rstrip("/") for u in urls)
apex_slugs = set()
for u in apex_urls:
    if u == BASEA:
        apex_slugs.add("index.html")
    else:
        s = u[len(BASEA):].lstrip("/")
        apex_slugs.add(s if s.endswith(".html") else s + ".html")
print("5cd SI:", len(si_slugs))
print("apex sitemap:", len(apex_slugs))
print("in apex not 5cd:", len(apex_slugs - si_slugs))
print("in 5cd not apex:", len(si_slugs - apex_slugs))
print("sample apex-not-5cd:", sorted(apex_slugs - si_slugs)[:20])
print("sample 5cd-not-apex:", sorted(si_slugs - apex_slugs)[:20])