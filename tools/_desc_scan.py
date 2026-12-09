import os, re, json

ROOT = "content"
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
sm_slugs = set(re.findall(r"<loc>https://knox-demand\.pages\.dev/([^<]+)</loc>", sm))
si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p.get("slug") for p in si.get("pages", [])}
browse = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
br_slugs = set(re.findall(r'href="(page[^"]+)"', browse))

def desc_of(t):
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', t, re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*name=["\']description["\']', t, re.I)
    return m.group(1) if m else ""

def title_of(t):
    m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

patterns = [
    ("see_more", r"See more"),
    ("paren_num", r"\(\d{2,}\)"),
    ("real", r"\bReal\."),
    ("dup_phrase", r"A practical guide for\.?\s*$"),
    ("licensed", r"licensed\.$"),
    ("ends_for", r"\bfor\.$"),
    ("double_space", r"  +"),
    ("space_dot", r" \."),
    ("ends_and", r"\band\.$"),
    ("ends_the", r"\bthe\.$"),
    ("ends_a", r"\ba\.$"),
]

count = 0
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html"):
        continue
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    d = desc_of(t)
    if not d:
        continue
    hits = [name for name, pat in patterns if re.search(pat, d, re.I)]
    if hits:
        count += 1
        print(f, len(d), hits, "S" if f in sm_slugs else "", "G" if f in si_slugs else "", "B" if f in br_slugs else "", "|", d[:200])
print("flagged:", count)