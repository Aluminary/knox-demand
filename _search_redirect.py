import http.client

BASE = "5cd66aa1.knox-demand.pages.dev"

def head(path):
    conn = http.client.HTTPSConnection(BASE, timeout=20)
    conn.request("HEAD", path)
    resp = conn.getresponse()
    h = {k.lower(): v for k, v in resp.getheaders()}
    conn.close()
    return resp.status, h.get("location"), h.get("x-robots-tag")

for p in ["/search.html", "/search", "/index.html", "/", "/page01-afford.html", "/page01-afford"]:
    print(p, head(p))