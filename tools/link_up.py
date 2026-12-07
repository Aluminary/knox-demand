"""Add a related-guides block to live pages that don't have one.

Links are chosen by topic keywords from the page's own slug/title, so the
inbound/outbound graph is relevant instead of random.
"""
import os, re, html

ROOT = "content"
FUNCTIONAL = {"index.html", "about.html", "browse.html", "search.html", "glossary.html"}

srcs = set()
for line in open(f"{ROOT}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

live = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html") and f not in srcs]
live_set = set(live)

TOPICS = {
    "plumbing": ["plumbing", "drain", "sink", "toilet", "pipe", "faucet", "leak"],
    "electrical": ["electrical", "outlet", "breaker", "wiring", "light", "circuit"],
    "hvac": ["hvac", "furnace", "air-condition", "air-conditioner", "duct", "thermostat", "ventilation"],
    "roof": ["roof", "gutter", "shingle", "flashing"],
    "appliance": ["appliance", "washer", "dryer", "fridge", "refrigerator", "oven", "dishwasher"],
    "flooring": ["flooring", "carpet", "tile", "vinyl", "hardwood"],
    "painting": ["paint", "painting", "primer"],
    "lawn": ["lawn", "yard", "garden", "mulch", "landscap"],
    "pest": ["pest", "bug", "rodent", "mouse", "ant", "termite"],
    "cleaning": ["clean", "mold", "mildew", "dust"],
    "garage": ["garage", "door", "tool"],
    "basement": ["basement", "moisture", "flood", "damp"],
    "exterior": ["exterior", "siding", "window", "deck", "fence"],
    "sewing": ["sew", "tailor", "fabric", "clothing", "dry-clean"],
}

def topics_for(name):
    text = name.lower()
    hits = {}
    for topic, kws in TOPICS.items():
        n = sum(text.count(k) for k in kws)
        if n:
            hits[topic] = n
    return sorted(hits, key=hits.get, reverse=True)

pools = {}
for topic in TOPICS:
    pools[topic] = [f for f in live if any(k in f.lower() for k in TOPICS[topic])]

def related_for(name, n=6):
    scores = []
    for topic in topics_for(name):
        for f in pools.get(topic, []):
            if f != name:
                scores.append((topics_for(name).index(topic), f))
    # dedupe, keep order
    seen, out = set(), []
    for _, f in sorted(scores):
        if f in out:
            continue
        out.append(f)
        if len(out) >= n:
            break
    if len(out) < n:
        for f in live:
            if f != name and f not in out and f not in FUNCTIONAL:
                out.append(f)
            if len(out) >= n:
                break
    return out[:n]

def page_title(f):
    h = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    t = re.sub(r"\s+", " ", m.group(1)).strip() if m else f
    return re.sub(r"\s*\|\s*Knox Demand\s*$", "", t, flags=re.I) or f

TITLES = {f: page_title(f) for f in live}

BLOCK_TMPL = '''<div style="margin:28px 0;padding:18px 20px;background:#f5f7f9;border:1px solid #e3e7ea;border-radius:10px;">
  <h2 style="margin:0 0 8px;font-size:18px;">Related guides</h2>
  <ul style="margin:0;padding-left:20px;">
{lis}
  </ul>
</div>'''

added = 0
skipped = 0
for f in live:
    if f in FUNCTIONAL:
        continue
    path = os.path.join(ROOT, f)
    h = open(path, encoding="utf-8", errors="ignore").read()
    if "Related guides" in h:
        skipped += 1
        continue
    links = related_for(f, 6)
    if not links:
        continue
    lis = "\n".join(f'<li><a href="{html.escape(l)}">{html.escape(TITLES.get(l, l))}</a></li>' for l in links)
    block = BLOCK_TMPL.format(lis=lis)
    if "</main>" in h:
        h = h.replace("</main>", block + "\n</main>", 1)
    else:
        h = h.replace("</body>", block + "\n</body>", 1)
    open(path, "w", encoding="utf-8").write(h)
    added += 1

print("added related blocks:", added, "already had:", skipped, "live:", len(live))

# validate every link in every live page resolves to a live file or functional page
bad = []
for f in live:
    h = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    for href in re.findall(r'href="([^"]+)"', h):
        if href.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
            continue
        p = href.split("#")[0].split("?")[0]
        if not p:
            continue
        if p == "/":
            p = "index.html"
        elif not p.endswith(".html"):
            p += ".html"
        if not os.path.exists(os.path.join(ROOT, p)):
            bad.append((f, href))
print("broken links after pass:", len(bad), bad[:5])