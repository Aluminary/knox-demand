"""Rebuild browse.html as a real index of every live page (not redirected)."""
import os, re, html, json

root = "content"
skip = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        skip.add(line.split()[0].lstrip("/"))

site_pages = {"index.html", "browse.html", "search.html", "contact.html", "terms.html", "glossary.html", "404.html", "about.html", "privacy.html", "business.html"}

def read(p):
    try:
        return open(p, encoding="utf-8", errors="ignore").read()
    except OSError:
        return ""

def title_of(h, f):
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    t = re.sub(r"\s+", " ", m.group(1)).strip() if m else f
    t = re.sub(r"\s*\|\s*Knox Demand\s*$", "", t, flags=re.I)
    return t or f

def desc_of(h):
    m = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    return html.unescape(m.group(1)) if m else ""

pages = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in skip or f in site_pages:
        continue
    h = read(os.path.join(root, f))
    url = "/" if f == "index.html" else "/" + f
    pages.append((url, title_of(h, f), desc_of(h), f))

cards = []
for url, title, desc, f in pages:
    d = (desc or title)[:180]
    cards.append(
        f'<a class="card" href="{f}"><span class="t">{html.escape(title)}</span>'
        f'<span class="d">{html.escape(d)}</span></a>'
    )

schema = json.dumps({
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Organization",
            "@id": "https://knox-demand.pages.dev/#organization",
            "name": "Knox Demand",
            "url": "https://knox-demand.pages.dev/",
            "description": "Practical home repair and home maintenance guides for Knoxville homeowners."
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://knox-demand.pages.dev/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": "https://knox-demand.pages.dev/browse.html"}
            ]
        }
    ]
}, indent=2)

doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Browse Every Home Repair and Maintenance Guide | Knox Demand</title>
<meta name="description" content="Browse every Knox Demand guide to home repair, maintenance, and outdoor care for Knoxville homeowners. Filter by symptom, room, or tool to find the right fix.">
<meta property="og:title" content="Browse Every Home Repair and Maintenance Guide | Knox Demand">
<meta property="og:description" content="Browse every Knox Demand guide to home repair, maintenance, and outdoor care for Knoxville homeowners. Filter by symptom, room, or tool to find the right fix.">
<meta property="og:type" content="website">
<meta property="og:image" content="img-fireplace.jpg">
<meta name="image" content="img-fireplace.jpg">
<link rel="canonical" href="https://knox-demand.pages.dev/browse.html">
<meta property="og:url" content="https://knox-demand.pages.dev/browse.html">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
:root{{--fg:#16202b;--muted:#5b6770;--accent:#1f4e79;--border:#e3e7ea;--soft:#f5f7f9;}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Nunito',system-ui,sans-serif;line-height:1.6;color:var(--fg);background:#fff}}
a{{color:var(--accent);text-decoration:none}}
.site-header{{background:var(--accent);color:#fff;position:sticky;top:0;z-index:10}}
.site-header .inner{{max-width:1100px;margin:0 auto;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}}
.brand{{color:#fff;font-size:19px;font-weight:700}}
.site-nav a{{color:#e8f0f8;margin-left:16px;font-size:14px}}
main{{max-width:1100px;margin:0 auto;padding:32px 20px 64px}}
h1{{font-size:30px;line-height:1.2;margin-bottom:8px}}
.meta{{color:var(--muted);font-size:14px;margin-bottom:20px}}
input[type=search]{{width:100%;max-width:420px;padding:12px 14px;font-size:16px;border:1px solid var(--border);border-radius:10px;margin:0 0 22px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}}
.card{{display:block;border:1px solid var(--border);border-radius:12px;padding:14px 16px;background:#fff;transition:.15s}}
.card:hover{{border-color:var(--accent);box-shadow:0 4px 14px rgba(31,78,121,.10);transform:translateY(-1px)}}
.card .t{{display:block;font-weight:700;font-size:16px;line-height:1.3;margin-bottom:4px}}
.card .d{{display:block;font-size:14px;color:var(--muted)}}
footer{{max-width:1100px;margin:0 auto;padding:0 20px 48px;color:var(--muted);font-size:13px;border-top:1px solid var(--border)}}
</style>
<script type="application/ld+json">
{schema}
</script>
</head>
<body>
<header class="site-header"><div class="inner">
<a class="brand" href="index.html">Knox <span>Demand</span></a>
<nav class="site-nav">
<a href="index.html">Home</a>
<a href="glossary.html">Topics</a>
<a href="search.html">Search</a>
</nav>
</div></header>
<main>
<h1>Browse All Guides</h1>
<p class="meta">{len(pages)} live guides. Type to filter by symptom, room, or tool.</p>
<input type="search" id="q" placeholder="Filter guides (e.g. leak, breaker, mattress, garden)..." aria-label="Filter guides">
<div class="grid" id="grid">
{''.join(cards)}
</div>
</main>
<footer>Knox Demand: practical home repair and maintenance guides for Knoxville homeowners.</footer>
<p id="count" style="color:var(--muted);font-size:14px;margin:-14px 0 18px">{len(pages)} shown</p>
<script>
const q = document.getElementById('q');
const cards = Array.from(document.querySelectorAll('.card'));
q.addEventListener('input', () => {{
  const v = q.value.trim().toLowerCase();
  let n = 0;
  for (const c of cards) {{
    const hit = !v || c.textContent.toLowerCase().includes(v);
    c.style.display = hit ? '' : 'none';
    if (hit) n++;
  }}
  document.getElementById('count').textContent = n + ' shown';
}});
</script>
</body>
</html>
"""
open(f"{root}/browse.html", "w", encoding="utf-8").write(doc)
print("browse.html written with", len(pages), "guides")