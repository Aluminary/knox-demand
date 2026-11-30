#!/usr/bin/env python3
"""Write the improved search.html with professional layout."""
import os

BASE = "/c/Users/Nathans first comput/knox/content"

search_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Search — Knox Demand</title>
<meta name="description" content="Search the Knox Demand across all homeowner questions, guides, and maintenance tips." />
<meta property="og:title" content="Search | Knox Demand">
<meta property="og:type" content="website">
<meta property="og:url" content="https://01fc8521.knox-demand.pages.dev/search.html">
<meta property="og:image" content="https://01fc8521.knox-demand.pages.dev/logo.png">
<meta name="robots" content="index, follow" />
<link rel="stylesheet" href="style.css" />
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SearchPage",
  "name": "Knox Demand Search",
  "description": "Search the Knox Demand across all homeowner questions, guides, and maintenance tips.",
  "url": "https://01fc8521.knox-demand.pages.dev/search.html",
  "potentialAction": {
    "@type": "SearchAction",
    "target": "https://01fc8521.knox-demand.pages.dev/search.html?q={search_term_string}",
    "query-input": "required name=search_term_string"
  }
}
</script>
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <div class="logo">
      <div class="logo-icon">&#128205;</div>
      <div>
        <h1>Knox Demand</h1>
        <span>Homeowner Guides &amp; Maintenance</span>
      </div>
    </a>
    <nav>
      <a href="/index.html">Home</a>
      <a href="#results">Search Results</a>
    </nav>
  </div>
</header>

<main id="main">
  <section class="hero">
    <div class="hero-content">
      <h1>Search Home Topics</h1>
      <p>Find answers to every homeowner question &mdash; leaky faucets, mortgage pre-approval, HVAC maintenance, and more.</p>
      <div class="hero-actions">
        <a href="/index.html" class="btn btn-primary">&#8592; Back to Home</a>
        <button onclick="search()" class="btn btn-secondary">Search</button>
      </div>
    </div>
  </section>

  <div class="container">
    <div class="search-box">
      <input id="q" type="text" placeholder="Search home topics &mdash; e.g. leaky faucet, mortgage, lawn care..." autocomplete="off" />
      <button onclick="search()">Search</button>
    </div>

    <div id="count" class="count"></div>
    <div id="results"></div>
  </div>
</main>

<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-brand">
      <div class="logo">
        <div class="logo-icon">&#128205;</div>
        <div>
          <h3>Knox Demand</h3>
          <span>Homeowner Guides &amp; Maintenance</span>
        </div>
      </div>
    </div>
    <div class="footer-links">
      <h4>Categories</h4>
      <ul>
        <li><a href="/page01-afford.html">Buying &amp; Selling</a></li>
        <li><a href="/page03-leaky-faucet.html">Home Repair</a></li>
        <li><a href="/page04-hvac-filter.html">Climate &amp; Energy</a></li>
        <li><a href="/page05-unclog-sink.html">Kitchen &amp; Bath</a></li>
        <li><a href="/page15-checklist.html">Maintenance</a></li>
      </ul>
    </div>
    <div class="footer-links">
      <h4>Quick Links</h4>
      <ul>
        <li><a href="/search.html">Search Guides</a></li>
        <li><a href="/contact">Contact Us</a></li>
        <li><a href="/about">About Us</a></li>
        <li><a href="/privacy">Privacy Policy</a></li>
        <li><a href="/terms">Terms of Service</a></li>
      </ul>
    </div>
    <div class="footer-newsletter">
      <h4>Stay Updated</h4>
      <p>Get home repair tips and guides in your inbox.</p>
      <form class="newsletter-form" onsubmit="alert('Thanks for subscribing!'); return false;">
        <input type="email" placeholder="Your email" />
        <button type="submit">Subscribe</button>
      </form>
    </div>
  </div>
  <div class="footer-bottom">
    <p>&copy; 2026 Knox Demand. All rights reserved.</p>
  </div>
</footer>

<script>
function highlight(text, q) {
  if (!q) return text || "";
  const escapeRegex = (str) => str.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\$&");
  const escaped = escapeRegex(q);
  const re = new RegExp("(" + escaped + ")", "gi");
  const parts = text.split(new RegExp("(" + escaped + ")", "gi"));
  return parts.map(p => p.toLowerCase() === q.toLowerCase() ? "<strong>" + p + "</strong>" : p).join("");
}

function runSearch(q) {
  const results = document.getElementById("results");
  const count = document.getElementById("count");

  if (!q) {
    results.innerHTML = '<div class="empty">Type a keyword above to search the Knox Demand.</div>';
    count.textContent = "";
    return;
  }

  if (!window.__searchIndex) {
    results.innerHTML = '<div class="empty">Loading search index...</div>';
    count.textContent = "";
    fetch("search-index.json")
      .then(res => res.json())
      .then(data => {
        window.__searchIndex = data;
        runSearch(q);
      })
      .catch(err => {
        results.innerHTML = '<div class="empty">Search index unavailable. Please try again later.</div>';
      });
    return;
  }

  const matches = window.__searchIndex.pages
    .map(p => {
      const score = (p.keywords || []).filter(k => k.includes(q)).length;
      const bodyScore = (p.body_keywords || []).filter(k => k.includes(q)).length;
      const titleScore = p.title.toLowerCase().includes(q) ? 5 : 0;
      const descScore = p.description.toLowerCase().includes(q) ? 2 : 0;
      return { ...p, score: (titleScore * 10) + (descScore * 5) + (score * 2) + bodyScore };
    })
    .filter(x => x.score > 0)
    .sort((a, b) => b.score - a.score)
    .slice(0, 12);

  const html = matches.map(r => {
    const title = highlight(r.title, q);
    const desc = highlight(r.description, q);
    return '<div class="result-item"><a href="' + r.slug + '">' + title + '</a><div class="desc">' + desc + '</div><div class="url">' + r.slug + '</div></div>';
  }).join("");
  results.innerHTML = html;
  count.textContent = "Found " + matches.length + " page" + (matches.length !== 1 ? "s" : "") + ' for "' + q + '"';
}

function search() {
  const q = document.getElementById('q').value.trim().toLowerCase();
  runSearch(q);
}

window.addEventListener('DOMContentLoaded', function() {
  const q = document.getElementById('q').value.trim();
  if (q) {
    runSearch(q);
  }
});
</script>
</body>
</html>
"""

with open(os.path.join(BASE, "search.html"), "w") as f:
    f.write(search_html)
print("✅ search.html written successfully")
