#!/usr/bin/env python3
import json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
d = json.load(open("search-index.json", encoding="utf-8"))
index_norm = {re.sub(r"\.html?$", "", p["slug"]).lower() for p in d["pages"]}
root = {f for f in os.listdir(".") if f.endswith(".html")}
extras = sorted({re.sub(r"\.html?$", "", f) for f in root} - index_norm)

def get(path, timeout=15):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, ""

def check(slug):
    st, body = get("/" + slug)
    is_home = "Every Homeowner Question, Answered — in Plain English" in body or (len(body) < 8000 and "<title>Knox Demand | Every Homeowner Question, Answered</title>" in body)
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else None
    return slug, st, len(body), bool(title and "Knox Demand | Every Homeowner Question" == title), title

print("extras to test:", len(extras))
with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(check, extras))
real = [r for r in res if not r[3]]
home = [r for r in res if r[3]]
print("return homepage 200:", len(home))
print("return something else:", len(real))
for r in real[:20]:
    print("  ", r)
print("\nstatus counts:", {})
import collections
print(collections.Counter(r[1] for r in res))

print("\n=== about/glossary/search ===")
for p in ["/about", "/about.html", "/glossary", "/glossary.html", "/search", "/search.html"]:
    st, body = get(p)
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    print(f"{p:20} {st} len={len(body):6} title={re.sub(chr(92)+'s+',' ',t.group(1)).strip() if t else None!r}")

print("\n=== sitemap.xml live vs local ===")
st, body = get("/sitemap.xml")
print("live status", st, "len", len(body), "is_xml", body.lstrip().lower().startswith("<?xml"))
print("local sitemap is_xml:", open("sitemap.xml", encoding="utf-8", errors="replace").read().lstrip().lower().startswith("<?xml"))
print("live head:", body[:200].replace("\n", " "))

print("\n=== page04 live vs local schema/desc ===")
st, body = get("/page04-hvac-filter")
print("live has name=description:", 'name="description"' in body, "len", len(body))
print("live ld types:", re.findall(r'"@type"\s*:\s*"([^"]+)"', body))
