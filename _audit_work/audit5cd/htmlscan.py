import json
from html.parser import HTMLParser


class _Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ''
        self.in_title = False
        self.title_count = 0
        self.meta_desc = None
        self.meta_desc_count = 0
        self.h1 = []
        self._in_h1 = False
        self._h1buf = []
        self.ld = []
        self._in_ld = False
        self._ldbuf = []
        self.ld_count = 0
        self.links = []
        self._in_a = False
        self._abuf = []
        self._href = None
        self._text = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'title':
            self.in_title = True
            self.title_count += 1
        elif tag == 'meta' and a.get('name', '').lower() == 'description':
            self.meta_desc_count += 1
            if self.meta_desc is None:
                self.meta_desc = a.get('content')
        elif tag == 'h1':
            self._in_h1 = True
            self._h1buf = []
        elif tag == 'script' and 'ld+json' in a.get('type', '').lower():
            self._in_ld = True
            self._ldbuf = []
            self.ld_count += 1
        elif tag == 'a' and 'href' in a:
            self._in_a = True
            self._href = a['href']
            self._text = []

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self._in_h1 = False
            self.h1.append(' '.join(''.join(self._h1buf).split()))
        elif tag == 'script' and self._in_ld:
            self._in_ld = False
            txt = ''.join(self._ldbuf).strip()
            try:
                self.ld.append(json.loads(txt))
            except Exception:
                self.ld.append({'__invalid__': txt[:300]})
        elif tag == 'a' and self._in_a:
            self._in_a = False
            self.links.append((self._href, ' '.join(''.join(self._text).split())))

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self._in_h1:
            self._h1buf.append(data)
        if self._in_a:
            self._text.append(data)
        if self._in_ld:
            self._ldbuf.append(data)


def scan_html(text):
    p = _Scan()
    p.feed(text)
    ld_types = []
    bad_url = False
    faq_q = None
    article_img = None
    article_date = None
    breadcrumb = False
    invalid_json = 0
    for obj in p.ld:
        if isinstance(obj, dict) and obj.get('__invalid__'):
            invalid_json += 1
            continue
        if not isinstance(obj, dict):
            ld_types.append(str(obj))
            continue
        t = obj.get('@type')
        if isinstance(t, list):
            t = '/'.join(map(str, t))
        ld_types.append(str(t))
        if 'BreadcrumbList' in ld_types:
            breadcrumb = True
        if 'FAQPage' in ld_types:
            main = obj.get('mainEntity') or []
            faq_q = len(main) if isinstance(main, list) else 0
        if 'Article' in ld_types or 'BlogPosting' in ld_types:
            article_img = bool(obj.get('image'))
            article_date = bool(obj.get('datePublished') or obj.get('dateModified'))
        # recursive URL scan
        stack = [obj]
        while stack:
            v = stack.pop()
            if isinstance(v, dict):
                for x in v.values():
                    stack.append(x)
            elif isinstance(v, list):
                for x in v:
                    stack.append(x)
            elif isinstance(v, str) and 'https://https://' in v:
                bad_url = True
    return {
        'title': ' '.join(p.title.split()),
        'title_count': p.title_count,
        'meta_desc': p.meta_desc,
        'meta_desc_count': p.meta_desc_count,
        'h1': p.h1,
        'h1_count': len(p.h1),
        'ld_count': p.ld_count,
        'ld_types': ld_types,
        'ld_invalid': invalid_json,
        'ld_bad_url': bad_url,
        'faq_q': faq_q,
        'article_img': article_img,
        'article_date': article_date,
        'breadcrumb': breadcrumb,
        'links': p.links,
    }