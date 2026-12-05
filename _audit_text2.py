import json, re, hashlib, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0; self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "head", "template"): self.skip += 1
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "head", "template") and self.skip: self.skip -= 1
    def handle_data(self, data):
        if self.skip == 0: self.parts.append(data)

def fetch(url, follow=True):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        if follow:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status, r.geturl(), r.read()
        else:
            op = urllib.request.build_opener(NoRedirect)
            r = op.open(req, timeout=20)
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, url, b""
    except Exception as e:
        return 0, url, str(e).encode()

def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()

def main():
    D = json.load(open('content/search-index.json'))
    pages = D['pages'] if isinstance(D, dict) and 'pages' in D else D
    slugs = [p['slug'] for p in pages if p.get('slug')]
    print('slugs', len(slugs))
    jobs = [(s, True) for s in slugs] + [(s, False) for s in slugs]
    res = {}
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(fetch, BASE + "/" + (s[:-5] if s.endswith('.html') else s), follow): (s, follow) for s, follow in jobs}
        for i, f in enumerate(as_completed(futs), 1):
            s, follow = futs[f]
            try: res[(s, follow)] = f.result()
            except Exception as e: res[(s, follow)] = (0, '', str(e).encode())
            if i % 300 == 0: print('done', i, flush=True)
    out = []
    for s in slugs:
        st, final, body = res.get((s, True), (0, '', b''))
        hst, hfinal, _ = res.get((s, False), (0, '', b''))
        text = body.decode('utf-8', 'replace')
        p = Text(); p.feed(text)
        vis = norm(' '.join(p.parts))
        words = len(re.findall(r"[A-Za-z0-9']+", vis))
        m = re.search(r"<title[^>]*>(.*?)</title>", text, re.S|re.I)
        title = norm(re.sub(r"<[^>]+>", " ", m.group(1))) if m else ''
        m = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S|re.I)
        h1 = norm(re.sub(r"<[^>]+>", " ", m.group(1))) if m else ''
        out.append({'slug': s, 'plain_http': st, 'plain_final': final.replace(BASE, ''),
                    'html_http': hst, 'html_final': hfinal.replace(BASE, ''),
                    'words': words, 'body_sha1': hashlib.sha1(vis.encode()).hexdigest()[:16],
                    'title': title, 'h1': h1})
    json.dump(out, open('audit_cron_text.json', 'w'), indent=1)
    print('fetched', len(out))
    print('plain http', {x: sum(1 for r in out if r['plain_http'] == x) for x in sorted(set(r['plain_http'] for r in out))})
    print('html nofollow', {x: sum(1 for r in out if r['html_http'] == x) for x in sorted(set(r['html_http'] for r in out))})
    from collections import Counter
    c = Counter(r['body_sha1'] for r in out)
    print('unique body hashes', len(c), 'dup pages', sum(n for n in c.values() if n > 1), 'dup groups', sum(1 for n in c.values() if n > 1))
    for h, n in c.most_common(10):
        if n > 1:
            ex = next(r['slug'] for r in out if r['body_sha1'] == h)
            print(f'  {n:3d}  {ex}')
    ws = sorted(r['words'] for r in out)
    print('words min/median/max', ws[0], ws[len(ws)//2], ws[-1])
    print('words<300', sum(1 for r in out if r['words'] < 300), 'words<150', sum(1 for r in out if r['words'] < 150))

if __name__ == '__main__':
    main()