#!/usr/bin/env python3
import json, re, os
from html.parser import HTMLParser

ROOT = r"C:\Users\Nathans first comput\knox\content"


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


for f in ["page100_fabric-fabric-repair-services.html", "page01-afford.html", "page04-hvac-filter.html"]:
    p = P(); p.feed(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read())
    print("=" * 20, f, "scripts:", len(p.ld))
    for i, raw in enumerate(p.ld):
        try:
            d = json.loads(raw)
            print(f"  [{i}] keys={list(d)[:8] if isinstance(d, dict) else type(d)}")
            print("   ", json.dumps(d)[:500])
        except Exception as e:
            print(f"  [{i}] INVALID {e}: {raw[:200]}")
