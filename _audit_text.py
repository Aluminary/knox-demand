import json, re, hashlib, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

class T(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0; self.parts = []; self.title = []; self.in_title = False
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "head"): self.skip += 1
        if tag == "title": self.in_title = True
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "head") and self.skip: self.skip -= 1
        if tag == "title": self.in_title = False
    def handle_data(self, data):
        if self.skip == 0 and not self.in_title:
            self.parts.append(data)
        if self.in_title: self.title.append(data)

def fetch(url, follow=True):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    if not follow:
        op = urllib.request.build_opener(NoRedirect)
        try:
            r = op.open(req, timeout=20)
            return r.status, r.geturl(), r.read()
        except urllib.error.HTTPError as e:
            return e.code, url, b""
        except Exception as e:
            return 0, url, str(e).encode()
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, url, b""
    except Exception as e:
        return 0, url, str(e).encode()

def norm(s):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s

def main():
    D = json.load(open('content/search-index.json'))
    pages = D['pages'] if isinstance(D, dict) and 'pages' in D else D
    slugs = [p['slug'] for p in pages if p.get('slug')]
    print('slugs', len(slugs))
    rows = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(fetch, BASE + "/" + s[:-5] if s.endswith('.html') else BASE + "/" + s, True): s for s in slugs}
        futs2 = {ex.submit(fetch, BASE + "/" + s, False): s for s in slugs}
        for i, (f, s) in enumerate(list(futs.items()) + list(futs2.items())):
            try:
                st, final, body = f.result()
                s2 = s
                if not futs or True:
                    pass
                rows.append((s2, st, final, body))
            except Exception as e:
                rows.append((s, 0, '', str(e).encode()))
            if i % 200 == 0: print('done', i, flush=True)
    # rows has 1384; split into plain/follow and html/no-follow
    follow = {r[0]: r for r in rows[:len(slugs)]}
    nofollow = {r[0]: r for r in rows[len(slugs):]}
    out = []
    for s in slugs:
        st, final, body = follow.get(s, (0, '', b''))
        plain = norm(' '.join((T().feed(body.decode('utf-8','replace')) or T()) and [])) if False else ''
        p = T(); p.feed(body.decode('utf-8','replace'))
        text = norm(' '.join(p.parts))
        # strip header/nav noise crudely
        words = len(re.findall(r"[A-Za-z0-9']+", text))
        h1 = ''
        # H1 from regex
        m = re.search(r"<h1[^>]*>(.*?)</h1>", body.decode('utf-8','replace'), re.S|re.I)
        if m: h1 = norm(re.sub(r"<[^>]+>", " ", m.group(1)))
        out.append({'slug': s, 'plain_http': st, 'plain_final': final.replace(BASE,''),
                    'html_http_no_follow': nofollow.get(s, (0,'',''))[0],
                    'html_final_no_follow': nofollow.get(s, ('','',b''))[1],
                    'words': words, 'body_sha1': hashlib.sha1(text.encode()).hexdigest()[:16],
                    'title': norm(''.join(p.title)), 'h1': h1, 'text': text[:2000]})
    json.dump(out, open('audit_cron_text.json', 'w'), indent=1)
    print('fetched', len(out))
    print('plain http', {x: sum(1 for r in out if r['plain_http']==x) for x in set(r['plain_http'] for r in out)})
    print('html nofollow', {x: sum(1 for r in out if r['html_http_no_follow']==x) for x in set(r['html_http_no_follow'] for r in out)})
    print('html final nofollow', {x: sum(1 for r in out if r['html_final_no_follow']==x) for x in set(r['html_final_no_follow'] for r in out)})
    from collections import Counter
    c = Counter(r['body_sha1'] for r in out)
    print('unique body hashes', len(c), 'dup pages', sum(n for n in c.values() if n>1), 'dup groups', sum(1 for n in c.values() if n>1))
    print('top body clusters')
    for h, n in c.most_common(10):
        if n > 1:
            ex = next(r['slug'] for r in out if r['body_sha1']==h)
            print(f'  {n:3d}  {ex}')
    print('word count min/median/max', min(r['words'] for r in out), sorted(r['words'] for r in out)[len(out)//2], max(r['words'] for r in out))
    print('words<300', sum(1 for r in out if r['words']<300), 'words<150', sum(1 for r in out if r['words']<150))

if __name__ == '__main__':
    main()