import os, json, re

base = r"C:\Users\Nathans first comput\knox"
content = os.path.join(base, "content")
si = json.load(open(os.path.join(base, "_live_si.json"), encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}

files = sorted(f for f in os.listdir(content) if f.lower().endswith(".html"))
page_files = [f for f in files if re.match(r"^page\d+", f, re.I)]
print("page*.html:", len(page_files))
print("page*.html not in index:", [f for f in page_files if f not in si_slugs])
print("index entries not page*.html:", sorted(s for s in si_slugs if not re.match(r"^page\d+", s, re.I)))

# duplicate-ish: page08 vs page06
for f in ["page06-electrical.html", "page08-electrical.html"]:
    p = os.path.join(content, f)
    txt = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", txt, re.S | re.I)
    print("\n", f, "bytes", len(txt))
    print(" title:", t.group(1).strip()[:120] if t else "NONE")
    print(" h1:", re.sub(r"<[^>]+>", " ", h1.group(1)).strip()[:120] if h1 else "NONE")
    print(" has Tripped Circuit Breaker:", "Tripped Circuit Breaker" in txt)
    print(" has Tripped Breaker:", "Tripped Breaker" in txt)