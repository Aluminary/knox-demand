import re, os, json, collections
ROOT = "content"
files = sorted(f for f in os.listdir(ROOT) if f.endswith(".html") and not f.startswith(("dummy", "live_", "analyze", "audit")))

def parse(h):
    t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S | re.I)
    meta = m.group(1).strip() if m else ""
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    ld = re.findall(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", h, re.S | re.I)
    types, bad = [], 0
    for b in ld:
        try:
            d = json.loads(b)
            nodes = d.get("@graph", []) if isinstance(d, dict) and isinstance(d.get("@graph"), list) else [d]
            for n in nodes:
                if isinstance(n, dict) and n.get("@type"):
                    types.append(n["@type"] if isinstance(n["@type"], str) else ",".join(map(str, n["@type"])))
            if "https://https://" in json.dumps(d):
                bad += 1
        except Exception:
            bad += 1
    return title, meta, h1, types, bad

stats = collections.Counter()
rows = []
for f in files:
    h = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    title, meta, h1, types, bad = parse(h)
    tl, ml = len(title), len(meta)
    flags = []
    if not title: flags.append("no title")
    if tl > 60: flags.append(f"title>60 ({tl})")
    if not meta: flags.append("no meta")
    if ml > 160: flags.append(f"meta>160 ({ml})")
    if not h1: flags.append("no H1")
    elif len(h1) > 1: flags.append(f"{len(h1)} H1")
    if bad: flags.append(f"bad LD {bad}")
    if not types and f not in ("browse.html", "glossary.html", "about.html", "privacy.html"):
        flags.append("no LD")
    if re.match(r"^(page\d+\s+|\d+\s)", f) or re.match(r"^\d+\s", title):
        flags.append("page-number title")
    if re.search(r"\b(page\d+|index|about|search|browse|glossary|privacy)\s*[|\-–—]", title, re.I) and re.match(r"^(page\d+\b|\d+\b)", title):
        flags.append("slug-style title")
    if flags:
        stats["flagged"] += 1
        rows.append((f, tl, ml, len(h1), ",".join(types) or "none", "; ".join(flags)))
    else:
        stats["ok"] += 1

print("files", len(files), "stats", stats)
print("flagged rows", len(rows))
for r in rows:
    print(f"{r[0]:<62} T={r[1]:<3} M={r[2]:<3} H1={r[3]} LD={r[4]:<20} {r[5]}")
