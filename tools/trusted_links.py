"""Add a 'Trusted resources' block (big, reputable links) to the real guide pages."""
import os, re

ROOT = "content"
FUNCTIONAL = {"index.html", "about.html", "browse.html", "search.html", "glossary.html", "privacy.html", "terms.html"}

srcs = set()
for line in open(f"{ROOT}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

live = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html") and f not in srcs and f not in FUNCTIONAL]

GENERAL = [
    ("Home Depot", "https://www.homedepot.com"),
    ("Lowe's", "https://www.lowes.com"),
    ("Angi", "https://www.angi.com"),
    ("Thumbtack", "https://www.thumbtack.com"),
    ("ENERGY STAR", "https://www.energystar.gov"),
    ("EPA", "https://www.epa.gov"),
    ("Consumer Reports", "https://www.consumerreports.org"),
]

SETS = {
    "plumb": [("Roto-Rooter", "https://www.roto-rooter.com"), ("Home Depot", "https://www.homedepot.com"),
              ("Lowe's", "https://www.lowes.com"), ("Angi", "https://www.angi.com"),
              ("EPA", "https://www.epa.gov"), ("Thumbtack", "https://www.thumbtack.com")],
    "electric": [("ESFI", "https://www.esfi.org"), ("Home Depot", "https://www.homedepot.com"),
                 ("Lowe's", "https://www.lowes.com"), ("Angi", "https://www.angi.com"),
                 ("Thumbtack", "https://www.thumbtack.com")],
    "hvac": [("Trane", "https://www.trane.com"), ("Carrier", "https://www.carrier.com"),
             ("ENERGY STAR", "https://www.energystar.gov"), ("EPA", "https://www.epa.gov"),
             ("Angi", "https://www.angi.com"), ("Thumbtack", "https://www.thumbtack.com")],
    "roof": [("Home Depot", "https://www.homedepot.com"), ("Lowe's", "https://www.lowes.com"),
             ("Angi", "https://www.angi.com"), ("Thumbtack", "https://www.thumbtack.com"),
             ("EPA", "https://www.epa.gov")],
    "appliance": [("Home Depot", "https://www.homedepot.com"), ("Lowe's", "https://www.lowes.com"),
                 ("Whirlpool", "https://www.whirlpool.com"), ("GE Appliances", "https://www.geappliances.com"),
                 ("Angi", "https://www.angi.com")],
    "pest": [("Orkin", "https://www.orkin.com"), ("Terminix", "https://www.terminix.com"),
             ("EPA", "https://www.epa.gov"), ("Angi", "https://www.angi.com")],
    "mattress": [("Consumer Reports", "https://www.consumerreports.org"), ("Home Depot", "https://www.homedepot.com"),
                ("Lowe's", "https://www.lowes.com")],
    "garden": [("Home Depot", "https://www.homedepot.com"), ("Lowe's", "https://www.lowes.com"),
              ("EPA", "https://www.epa.gov")],
}

def pick(name):
    n = name.lower()
    for key, links in SETS.items():
        if key in n:
            return links
    return GENERAL

BLOCK = '''<div style="margin:28px 0;padding:18px 20px;background:#f5f7f9;border:1px solid #e3e7ea;border-radius:10px;">
  <h2 style="margin:0 0 8px;font-size:18px;">Trusted resources</h2>
  <p style="margin:0 0 10px;font-size:14px;color:#5b6770;">Big, established names worth knowing for supplies, estimates, and safety guidance.</p>
  <ul style="margin:0;padding-left:20px;font-size:15px;">
{lis}
  </ul>
</div>'''

added = 0
for f in live:
    path = os.path.join(ROOT, f)
    h = open(path, encoding="utf-8", errors="ignore").read()
    if "Trusted resources" in h:
        continue
    links = pick(f)
    lis = "\n".join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{n}</a></li>' for n, u in links)
    block = BLOCK.format(lis=lis)
    if "</main>" in h:
        h = h.replace("</main>", block + "\n</main>", 1)
    else:
        h = h.replace("</body>", block + "\n</body>", 1)
    open(path, "w", encoding="utf-8").write(h)
    added += 1

print("added trusted resources:", added, "of", len(live))