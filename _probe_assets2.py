#!/usr/bin/env python3
import urllib.request, re, os, hashlib

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path, timeout=20):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()

print("=== local style.css head ===")
try:
    s = open("style.css", encoding="utf-8", errors="replace").read()
    print(len(s), repr(s[:200]))
except Exception as e:
    print("ERR", e)

print("\n=== live page01 head ===")
st, hd, raw = get("/page01-afford")
html = raw.decode("utf-8", "replace")
print(st, hd.get("content-type"), len(raw))
print(html[:2500])

print("\n=== asset probes ===")
for p in ["/logo.png", "/style.css", "/page01-afford", "/content/page01-afford.html", "/nonexistent-page-xyz"]:
    st, hd, raw = get(p)
    print(f"{p:45} {st} {hd.get('content-type')} len={len(raw)} robots={hd.get('x-robots-tag')} starts={raw[:40]!r}")
