import urllib.request, re, hashlib
from html.parser import HTMLParser
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
class T(HTMLParser):
    def __init__(self): super().__init__(); self.skip=0; self.parts=[]
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style','noscript','head','template'): self.skip+=1
    def handle_endtag(self, tag):
        if tag in ('script','style','noscript','head','template') and self.skip: self.skip-=1
    def handle_data(self, data):
        if self.skip==0: self.parts.append(data)
def get(path):
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev"+path, headers={"User-Agent":UA})
    with urllib.request.urlopen(req, timeout=20) as r: return r.read().decode('utf-8','replace')
def norm_text(s):
    p=T(); p.feed(s); return re.sub(r'\s+',' ',' '.join(p.parts)).strip()
home = get('/')
print('home', len(home), hash(norm_text(home)))
for path in ['/about.html','/glossary.html','/page08-electrical.html','/page500-story-home-journey.html.html','/page501-story-home-fixes-planting.html.html','/dummy_check.html','/live_home.html','/live_p01.html','/live_p03.html','/live_p19.html','/live_page01.html','/search.html']:
    try:
        b = get(path)
        print(path, len(b), hash(norm_text(b)), 'IDENTICAL' if norm_text(b)==norm_text(home) else 'different')
    except Exception as e:
        print(path, 'ERR', e)