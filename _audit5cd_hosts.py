import urllib.request
from bs4 import BeautifulSoup

def probe(host, path="/"):
    url = f"https://{host}{path}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        body = r.read().decode("utf-8", "replace")
        s = BeautifulSoup(body, "html.parser")
        t = s.title.get_text(strip=True) if s.title else ""
        m = s.find("meta", attrs={"name": "description"})
        meta = (m.get("content") or "").strip() if m else ""
        h1 = [h.get_text(" ", strip=True) for h in s.find_all("h1")]
        print(f"{host:<40} {path:<20} http={r.status} bytes={len(body)} xrobots={r.headers.get('x-robots-tag')} title={t[:60]!r} meta={len(meta)} h1={len(h1)}")
    except Exception as e:
        print(f"{host:<40} {path:<20} ERR {e}")

for host in ["5cd66aa1.knox-demand.pages.dev", "e70725fe.knox-demand.pages.dev", "49ac77ed.knox-demand.pages.dev"]:
    for p in ["/", "/page01-afford"]:
        probe(host, p)
