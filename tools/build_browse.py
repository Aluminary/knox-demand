#!/usr/bin/env python3
"""Rebuild browse.html from search-index.json with a clean, filterable layout."""
import html
import json
import os

CONTENT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content"))

with open(os.path.join(CONTENT, "search-index.json"), encoding="utf-8") as f:
    data = json.load(f)

pages = data["pages"]
guides = [p for p in pages if p["slug"].startswith("page") and p["slug"].endswith(".html")]
site_pages = [p for p in pages if not p["slug"].startswith("page") and p["slug"] not in ("index.html", "browse.html")]

guides.sort(key=lambda p: p["title"].lower())
site_pages.sort(key=lambda p: p["title"].lower())


def esc(value):
    return html.escape(str(value or ""), quote=True)


def card(page):
    return (
        '<a class="guide-card" href="{href}">'
        '<span class="cat">{cat}</span>'
        '<span class="t">{title}</span>'
        '<span class="d">{desc}</span>'
        '<span class="go">Open guide →</span>'
        '</a>'
    ).format(
        href=esc(page["slug"]),
        cat=esc(page.get("category", "Guide")),
        title=esc(page.get("title", "")),
        desc=esc((page.get("description") or "")[:180]),
    )


cards = "\n".join(card(p) for p in guides)
site_cards = "\n".join(card(p) for p in site_pages)

categories = ["All categories"]
for p in guides:
    cat = p.get("category", "Guide")
    if cat not in categories:
        categories.append(cat)
categories.sort()
options = "\n        ".join(f'<option value="{esc(c)}">{esc(c)}</option>' for c in categories)

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Browse All Guides | Knox Demand</title>
<meta name="description" content="Browse every Knox Demand guide for Knoxville homeowners — 696 home repair guides covering plumbing, HVAC, electrical, roofing, safety, and more.">
<meta property="og:title" content="Browse All Guides | Knox Demand">
<meta property="og:description" content="Browse every Knox Demand guide by category or keyword. 696 home repair guides for Knoxville homeowners.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://3cae537a.knox-demand.pages.dev/browse.html">
<meta property="og:image" content="https://3cae537a.knox-demand.pages.dev/img-home.png">
<meta name="robots" content="index, follow" />
<link rel="stylesheet" href="site.css" />
</head>
<body>

<header class="site-header">
  <div class="header-inner">
    <a href="index.html" class="brand">
      <span class="brand-mark">🏠</span>
      <span class="brand-text">
        <strong>Knox Demand</strong>
        <span>Homeowner guides</span>
      </span>
    </a>
    <nav class="nav-main" aria-label="Main">
      <a href="index.html">Home</a>
      <a href="browse.html" aria-current="page">Browse</a>
      <a href="search.html">Search</a>
      <a href="glossary.html">Glossary</a>
      <a href="business.html">For Business</a>
    </nav>
    <div class="header-cta">
      <a href="business.html" class="btn-business">Work with me</a>
    </div>
  </div>
</header>

<main>
  <section class="search-hero" style="padding:52px 0 60px">
    <div class="container">
      <p class="eyebrow" style="color:#ffb08a">The full library</p>
      <h1>Browse All Guides</h1>
      <p style="color:#d6e0e8;font-size:18px;max-width:720px">{len(guides):,} guides, filtered by category or keyword. Every card opens the full guide.</p>
      <div class="search-box-new" style="margin-top:24px">
        <input id="filter" type="search" placeholder="Filter guides — e.g. leak, breaker, mattress, garden..." aria-label="Filter guides" />
        <button type="button" onclick="document.getElementById('filter').focus()">Search</button>
      </div>
      <div class="filter-row" style="margin-top:16px;justify-content:flex-start;gap:14px;flex-wrap:wrap">
        <label for="category-filter" style="color:#cfdce6">Category:</label>
        <select id="category-filter" class="filter-select" style="background:#fff;color:var(--ink)">
          {options}
        </select>
        <span id="count" class="muted" style="color:#cfdce6;font-size:13px;font-weight:700"></span>
      </div>
    </div>
  </section>

  <section class="results-wrap" style="margin-top:34px">
    <div class="results" id="grid">
      {cards}
    </div>
    <div id="browse-empty" class="empty-state" style="display:none;margin-top:20px">
      <h3>No guides match that filter.</h3>
      <p>Try a broader word or another category. You can also use the search page for symptom-based queries.</p>
      <p style="margin-top:18px"><a href="search.html" style="font-weight:900">Use search →</a></p>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <p class="eyebrow">Site pages</p>
        <h2>The rest of the site</h2>
        <p>About, contact, search, glossary, legal pages, and the business page.</p>
      </div>
      <div class="category-grid">
        {site_cards}
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="footer-grid">
    <div class="footer-brand-content">
      <a href="index.html" class="brand">
        <span class="brand-mark">🏠</span>
        <span class="brand-text">
          <strong>Knox Demand</strong>
          <span>Homeowner guides</span>
        </span>
      </a>
      <p>Practical home repair and maintenance guides for Knoxville homeowners. Free to read, written for real houses and real budgets.</p>
    </div>
    <div class="footer-col">
      <h4>Guides</h4>
      <ul>
        <li><a href="browse.html">Browse all guides</a></li>
        <li><a href="search.html">Search guides</a></li>
        <li><a href="glossary.html">Glossary</a></li>
        <li><a href="page01-afford.html">Buying &amp; selling</a></li>
        <li><a href="page09-hvac-system.html">HVAC &amp; climate</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h4>Knox Demand</h4>
      <ul>
        <li><a href="about.html">About us</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="privacy.html">Privacy policy</a></li>
        <li><a href="terms.html">Terms of service</a></li>
        <li><a href="business.html">For Business</a></li>
      </ul>
    </div>
    <div class="footer-col footer-newsletter">
      <h4>Stay updated</h4>
      <p>Get a short note when a new guide is posted.</p>
      <form class="newsletter-form" onsubmit="alert('Thanks — this demo form does not collect emails yet.'); return false;">
        <input type="email" placeholder="Your email" aria-label="Your email" />
        <button type="submit">Subscribe</button>
      </form>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 Knox Demand. All rights reserved.</span>
    <span>Made in Knoxville, TN · <a href="business.html" style="color:#9fb0bd">For Business</a></span>
  </div>
</footer>

<style>
.guide-card{{
  display:flex;flex-direction:column;gap:6px;
  background:#fff;border:1px solid var(--border);border-radius:14px;
  padding:18px 20px;transition:border-color .15s,box-shadow .15s,transform .15s;
  color:var(--ink);
}}
.guide-card:hover{{border-color:var(--accent);box-shadow:var(--shadow);transform:translateY(-2px);text-decoration:none}}
.guide-card .cat{{
  font-size:10.5px;font-weight:900;letter-spacing:.08em;text-transform:uppercase;
  color:var(--green-dark);background:#e8f2e8;padding:4px 8px;border-radius:999px;
  align-self:flex-start;
}}
.guide-card .t{{font-family:'Fredoka',sans-serif;font-size:18px;font-weight:700;line-height:1.25}}
.guide-card .d{{font-size:13.5px;color:var(--muted);line-height:1.5}}
.guide-card .go{{font-size:13px;font-weight:900;color:var(--accent);margin-top:auto}}
</style>

<script>
(function(){{
  var input = document.getElementById('filter');
  var category = document.getElementById('category-filter');
  var count = document.getElementById('count');
  var empty = document.getElementById('browse-empty');
  var grid = document.getElementById('grid');
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.guide-card'));

  function apply(){{
    var term = input.value.trim().toLowerCase();
    var cat = category.value;
    var visible = 0;
    cards.forEach(function(card){{
      var text = card.textContent.toLowerCase();
      var cardCat = card.querySelector('.cat').textContent.trim();
      var show = (cat === 'All categories' || cardCat === cat) && (term === '' || text.indexOf(term) !== -1);
      card.style.display = show ? '' : 'none';
      if (show) visible++;
    }});
    count.textContent = visible + ' of ' + cards.length + ' guides';
    empty.style.display = visible === 0 ? '' : 'none';
  }}

  input.addEventListener('input', apply);
  category.addEventListener('change', apply);
  apply();
}}) ();
</script>
</body>
</html>
"""

out = os.path.join(CONTENT, "browse.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(page)
print(f"wrote {out}: {len(guides)} guides, {len(site_pages)} site pages, {os.path.getsize(out)/1024:.1f} KB")