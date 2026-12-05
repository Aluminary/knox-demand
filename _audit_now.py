#!/usr/bin/env python3
import json, os, subprocess, re, sys

ROOT = r"C:\Users\Nathans first comput\knox"
os.chdir(ROOT)

d = json.load(open("search-index.json", encoding="utf-8"))
pages = d.get("pages", [])
print("search-index pages:", len(pages))
print("top keys:", list(d.keys()))
slugs = [p.get("slug") for p in pages]
print("unique slugs:", len(set(slugs)))
print("first:", slugs[:5])
print("last:", slugs[-5:])

# files on disk
html_files = sorted([f for f in os.listdir(".") if f.endswith(".html")])
print("\nroot html files:", len(html_files))
print(html_files[:10])
content = sorted([f for f in os.listdir("content") if f.endswith(".html")])
print("content html files:", len(content))
print(content[:10])

# check which slugs are on disk
missing = [s for s in slugs if not os.path.exists(s) and not os.path.exists(os.path.join("content", s))]
print("\nslugs missing from disk:", len(missing))
print(missing[:20])
