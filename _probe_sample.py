#!/usr/bin/env python3
import urllib.request, re, json, random, os

BASE = "https://5cd66aa1.knox-demand.pages.dev"
d = json.load(open("search-index.json", encoding="utf-8"))
slugs = [p["slug"] for p in d["pages"]]
print("index pages:", len(slugs))

def get(path, timeout=15):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.read().decode("utf-8", "replace")

def info(body):
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else None
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    h1 = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip() for x in h1]
    return title, h1[:1]

random.seed(7)
sample = random.sample(slugs, 12) + slugs[-3:]
for s in sample:
    st, fin, body = get("/" + s[:-5])
    title, h1 = info(body)
    print(f"{s:55} {st} len={len(body):6} fallback={'Every Homeowner Question, Answered — in Plain English' in body} title={title!r} h1={h1}")
