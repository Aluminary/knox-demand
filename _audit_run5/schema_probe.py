#!/usr/bin/env python3
import json, re, urllib.request
from html.parser import HTMLParser

BASE = "https://5cd66aa1.knox-demand.pages.dev/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ld = []; self._ld = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._ld = []
    def handle_endtag(self, tag):
        if tag == "script" and self._ld is not None:
            self.ld.append("".join(self._ld)); self._ld = None
    def handle_data(self, d):
        if self._ld is not None: self._ld.append(d)


def get(path):
    req = urllib.request.Request(BASE + path, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


for path in ["", "page01-afford", "page04-hvac-filter"]:
    body = get(path)
    p = P(); p.feed(body)
    print("=" * 30, path or "HOME", "scripts:", len(p.ld))
    for i, raw in enumerate(p.ld):
        try:
            d = json.loads(raw)
        except Exception as e:
            print(f"  [{i}] INVALID JSON: {e}"); continue
        print(f"  [{i}] type={d.get('@type') if isinstance(d, dict) else type(d).__name__}")
        s = json.dumps(d)
        for m in re.finditer(r'https?://[^\s"\\]+', s):
            u = m.group(0)
            if "https://https" in u or u.count("://") > 1:
                print("     BAD URL:", u[:160])
        if i < 1 and len(s) < 1200:
            print("     ", s[:900])
