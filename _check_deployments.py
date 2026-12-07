import json, re
import requests
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"
H = {"User-Agent": UA}

def info(url):
    try:
        r = requests.get(url, timeout=30, headers=H, allow_redirects=True)
        soup = BeautifulSoup(r.text, "html.parser")
        title = soup.title.get_text(strip=True) if soup.title else ""
        m = soup.find("meta", attrs={"name": "description"})
        meta = m["content"] if m and m.get("content") else ""
        h1 = soup.find("h1")
        h1 = h1.get_text(" ", strip=True) if h1 else ""
        return {"url": r.url, "http": r.status_code, "ct": r.headers.get("content-type", ""),
                "xrobots": r.headers.get("x-robots-tag", ""), "title": title, "meta": meta, "h1": h1,
                "bytes": len(r.text)}
    except Exception as e:
        return {"url": url, "error": str(e)}

for host in ["3cae537a", "a2d8cfc8", "e70725fe", "6a017ec2", "5cd66aa1"]:
    u = f"https://{host}.knox-demand.pages.dev/"
    print("\n===", host, "===")
    r = info(u)
    for k in ["http", "xrobots", "title", "h1", "bytes"]:
        print(f"  {k}: {r.get(k)}")
    # search index
    try:
        r2 = requests.get(f"https://{host}.knox-demand.pages.dev/search-index.json", timeout=30, headers=H)
        d = r2.json()
        pages = d.get("pages", d) if isinstance(d, dict) else d
        print("  SI pages:", len(pages), "unique:", len(set(p["slug"] for p in pages)))
    except Exception as e:
        print("  SI ERR:", e)
    # sitemap
    try:
        r3 = requests.get(f"https://{host}.knox-demand.pages.dev/sitemap.xml", timeout=30, headers=H)
        urls = re.findall(r"<loc>(.*?)</loc>", r3.text)
        print("  sitemap:", r3.status_code, r3.headers.get("content-type"), len(urls), "urls; sample:", urls[0] if urls else None)
    except Exception as e:
        print("  sitemap ERR:", e)