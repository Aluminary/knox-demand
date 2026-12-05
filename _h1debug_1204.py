import json, re, urllib.request
from html.parser import HTMLParser
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.in_h1=False; self.h1s=[]; self.cur=''
    def handle_starttag(self, tag, attrs):
        if tag == 'h1': self.in_h1=True; self.cur=''
    def handle_endtag(self, tag):
        if tag == 'h1': self.in_h1=False; self.h1s.append(' '.join(self.cur.split()))
    def handle_data(self, data):
        if self.in_h1: self.cur += data

h = urllib.request.urlopen(urllib.request.Request(BASE + '/page01-afford.html', headers={'User-Agent': UA}), timeout=20).read().decode('utf-8','replace')
p = P(); p.feed(h)
print('parser h1s:', p.h1s)
print('regex h1s:', re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S|re.I))
print('all h1 count:', len(re.findall(r'<h1', h, re.I)))
print('occurrences of Knox Demand as h1:', len(re.findall(r'<h1[^>]*>\s*Knox Demand', h, re.I|re.S)))
rows = json.load(open('_live_audit_1204_fresh.json'))
for r in rows:
    if r['url'] in ('page01-afford.html','page02-preapproval.html','page03-leaky-faucet.html','page04-hvac-filter.html'):
        print(r['url'], 'count', r.get('h1_count'), 'h1', repr(r.get('h1'))[:120])