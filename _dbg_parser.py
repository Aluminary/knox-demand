import re, urllib.request
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta = []
        self.title = None
        self._t = None
    def handle_starttag(self, tag, attrs):
        if tag == "meta":
            self.meta.append(dict(attrs))
        if tag == "title":
            self._t = []
    def handle_endtag(self, tag):
        if tag == "title":
            self.title = "".join(self._t)
    def handle_data(self, data):
        if self._t is not None:
            self._t.append(data)

req = urllib.request.Request(BASE + "/page07-toilet", headers={"User-Agent": UA})
with urllib.request.urlopen(req, timeout=20) as r:
    html = r.read().decode("utf-8", "replace")

print("bytes", len(html))
p = P(); p.feed(html); p.close()
print("parser title:", repr(p.title))
print("num meta tags:", len(p.meta))
print("descriptions:", [m.get("content") for m in p.meta if m.get("name", "").lower() == "description"])
print("first 3 metas:", p.meta[:3])
raw = re.findall(r'<meta[^>]*name=["\']description["\'][^>]*>', html, re.I)
print("raw meta desc tags:", len(raw), raw[:2])