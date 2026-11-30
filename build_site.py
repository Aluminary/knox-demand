#!/usr/bin/env python3
"""Build the professional Knox Demand homepage and update related files."""

import os

BASE = "/c/Users/Nathans first comput/knox/content"

# ── 1. New index.html ──────────────────────────────────────────────────────
index_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Knox Demand | Every Homeowner Question, Answered</title>
<meta name="description" content="Knox Demand answers every homeowner question — buying, maintenance, plumbing, HVAC, roofing, and more. Practical guides for Knoxville and beyond." />
<meta property="og:title" content="Knox Demand | Every Homeowner Question, Answered">
<meta property="og:description" content="Answers to every homeowner question — buying, maintenance, repairs, and more. Written for Knoxville and beyond.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://01fc8521.knox-demand.pages.dev/">
<meta property="og:image" content="https://01fc8521.knox-demand.pages.dev/logo.png">
<meta name="robots" content="index, follow" />
<meta name="description" content="Knox Demand answers every homeowner question — buying, maintenance, plumbing, HVAC, roofing, and more. Practical guides for Knoxville and beyond." />
<link rel="stylesheet" href="style.css" />
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://01fc8521.knox-demand.pages.dev/",
  "name": "Knox Demand",
  "url": "https://01fc8521.knox-demand.pages.dev/",
  "logo": "https://01fc8521.knox-demand.pages.dev/logo.png",
  "sameAs": [
    "https://twitter.com/knoxdemand",
    "https://www.facebook.com/knoxdemand"
  ]
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How much house can I afford?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A common rule of thumb is that your total monthly housing payment should not exceed 28% of your gross monthly income. This includes principal, interest, taxes, and insurance (PITI)."
      }
    },
    {
      "@type": "Question",
      "name": "What is mortgage pre-approval?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Mortgage pre-approval is a lender's written estimate of how much you can borrow and at what rate, based on a review of your income, assets, and credit."
      }
    }
  ]
}
</script>
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <div class="logo">
      <div class="logo-icon">🏠</div>
      <div>
        <h1>Knox Demand</h1>
        <span>Homeowner Guides &amp; Maintenance</span>
      </div>
    </a>
    <nav>
      <a href="#categories">Categories</a>
      <a href="/search.html">Search</a>
      <a href="/contact">Contact</a>
    </nav>
  </div>
</header>

<main id="main">
  <section class="hero">
    <div class="hero-content">
      <h1>Every Homeowner Question, Answered</h1>
      <p>Expert guides for buying, fixing, maintaining, and enjoying your home. Built for Knoxville and beyond.</p>
      <div class="hero-actions">
        <a href="#categories" class="btn btn-primary">Browse Guides</a>
        <a href="search.html" class="btn btn-secondary">Search Home Topics</a>
      </div>
    </div>
  </section>

  <section class="categories" id="categories">
    <div class="container">
      <h2 class="section-title">Browse by Category</h2>
      <div class="category-grid">
        <div class="category-card">
          <div class="card-icon">🛠️</div>
          <h3>Home Repair</h3>
          <p>Fix leaks, repairs, electrical, plumbing &amp; more</p>
          <a href="#repairs">View all →</a>
        </div>
        <div class="category-card">
          <div class="card-icon">🏠</div>
          <h3>Buying &amp; Selling</h3>
          <p>Mortgages, pre-approval, closing costs &amp; more</p>
          <a href="#buying">View all →</a>
        </div>
        <div class="category-card">
          <div class="card-icon">🌿</div>
          <h3>Lawn &amp; Garden</h3>
          <p>Landscaping, gardening, pest control &amp; more</p>
          <a href="#garden">View all →</a>
        </div>
        <div class="category-card">
          <div class="card-icon">🍳</div>
          <h3>Kitchen &amp; Bath</h3>
          <p>Prep, cleaning, fixtures &amp; more</p>
          <a href="#kitchen">View all →</a>
        </div>
        <div class="category-card">
          <div class="card-icon">❄️</div>
          <h3>Climate &amp; Energy</h3>
          <p>HVAC, heating, cooling, insulation &amp; more</p>
          <a href="#climate">View all →</a>
        </div>
        <div class="category-card">
          <div class="card-icon">🛡️</div>
          <h3>Safety &amp; Security</h3>
          <p>Detectors, locks, fire safety &amp; more</p>
          <a href="#safety">View all →</a>
        </div>
      </div>
    </div>
  </section>

  <section class="featured-guides">
    <div class="container">
      <h2 class="section-title">Popular Guides</h2>
      <div class="featured-grid">
        <div class="featured-card">
          <div class="featured-icon">🏠</div>
          <h3>How Much House Can I Afford?</h3>
          <p>Calculate your budget with our mortgage guide</p>
          <a href="page01-afford.html">Read Guide →</a>
        </div>
        <div class="featured-card">
          <div class="featured-icon">🛠️</div>
          <h3>How to Fix a Leaky Faucet</h3>
          <p>Step-by-step DIY guide to stop water waste</p>
          <a href="page03-leaky-faucet.html">Read Guide →</a>
        </div>
        <div class="featured-card">
          <div class="featured-icon">❄️</div>
          <h3>How to Winterize Your Home</h3>
          <p>Protect your home from cold weather damage</p>
          <a href="page18-winterize.html">Read Guide →</a>
        </div>
        <div class="featured-card">
          <div class="featured-icon">🛡️</div>
          <h3>Home Safety Checklist</h3>
          <p>Essential safety tips every homeowner should know</p>
          <a href="page15-checklist.html">Read Guide →</a>
        </div>
      </div>
    </div>
  </section>

  <section class="recent-posts">
    <div class="container">
      <h2 class="section-title">Recent Articles</h2>
      <div class="post-grid">
        <article class="post-card">
          <div class="post-thumb">🏠</div>
          <div class="post-content">
            <h3>How Much House Can I Afford?</h3>
            <p>Learn how to calculate your home budget with our expert mortgage guide.</p>
            <a href="page01-afford.html">Read more →</a>
          </div>
        </article>
        <article class="post-card">
          <div class="post-thumb">🛠️</div>
          <div class="post-content">
            <h3>How to Fix a Leaky Faucet</h3>
            <p>Stop water waste with this simple DIY guide.</p>
            <a href="page03-leaky-faucet.html">Read more →</a>
          </div>
        </article>
        <article class="post-card">
          <div class="post-thumb">❄️</div>
          <div class="post-content">
            <h3>How to Winterize Your Home</h3>
            <p>Protect your home from cold weather and frozen pipes.</p>
            <a href="page18-winterize.html">Read more →</a>
          </div>
        </article>
        <article class="post-card">
          <div class="post-thumb">🛡️</div>
          <div class="post-content">
            <h3>Home Safety Checklist</h3>
            <p>Essential safety tips every homeowner should know.</p>
            <a href="page15-checklist.html">Read more →</a>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="about">
    <div class="container">
      <div class="about-grid">
        <div class="about-text">
          <h2>About Knox Demand</h2>
          <p>Knox Demand is your trusted source for home repair, maintenance, and improvement guides. We provide expert advice, practical tips, and step-by-step instructions to help you keep your home in top condition.</p>
          <p>Our goal is to make homeownership simpler, more affordable, and more enjoyable for everyone in Knoxville and beyond.</p>
        </div>
        <div class="about-stats">
          <div class="stat">
            <span class="stat-number">694</span>
            <span class="stat-label">Guides</span>
          </div>
          <div class="stat">
            <span class="stat-number">18+</span>
            <span class="stat-label">Categories</span>
          </div>
          <div class="stat">
            <span class="stat-number">20+</span>
            <span class="stat-label">Years of Experience</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="cta-section">
    <div class="container">
      <div class="cta-content">
        <h3>Have a Home Question?</h3>
        <p>Search our complete library of home repair and maintenance guides.</p>
        <a href="search.html" class="btn btn-primary btn-large">Search All Guides</a>
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-brand">
      <div class="logo">
        <div class="logo-icon">🏠</div>
        <div>
          <h3>Knox Demand</h3>
          <span>Homeowner Guides &amp; Maintenance</span>
        </div>
      </div>
    </div>
    <div class="footer-links">
      <h4>Categories</h4>
      <ul>
        <li><a href="#repairs">Home Repair</a></li>
        <li><a href="#buying">Buying &amp; Selling</a></li>
        <li><a href="#garden">Lawn &amp; Garden</a></li>
        <li><a href="#kitchen">Kitchen &amp; Bath</a></li>
        <li><a href="#climate">Climate &amp; Energy</a></li>
        <li><a href="#safety">Safety &amp; Security</a></li>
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

<script src="search.js"></script>
</body>
</html>
"""

with open(os.path.join(BASE, "index.html"), "w") as f:
    f.write(index_html)
print("✅ index.html written")

# ── 2. Search.html with professional layout ───────────────────────────────
search_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Search — Knox Demand</title>
<meta name="description" content="Search the Knox Demand across all homeowner questions, guides, and maintenance tips."/>
<meta property="og:title" content="Search | Knox Demand">
<meta property="og:type" content="website">
<meta property="og:url" content="https://01fc8521.knox-demand.pages.dev/search.html">
<meta property="og:image" content="https://01fc8521.knox-demand.pages.dev/logo.png">
<meta name="robots" content="index, follow" />
<meta name="description" content="Search the Knox Demand across all homeowner questions, guides, and maintenance tips."/>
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
      <div class="logo-icon">🔧</div>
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
      <p>Find answers to every homeowner question — leaky faucets, mortgage pre-approval, HVAC maintenance, and more.</p>
      <div class="hero-actions">
        <a href="/index.html" class="btn btn-primary">← Back to Home</a>
        <button onclick="search()" class="btn btn-secondary">Search</button>
      </div>
    </div>
  </section>

  <div class="container">
    <div class="search-box">
      <input id="q" type="text" placeholder="Search home topics — e.g. leaky faucet, mortgage, lawn care..." autocomplete="off" />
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
        <div class="logo-icon">🔧</div>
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
    return `<div class="result-item"><a href="${r.slug}">${title}</a><div class="desc">${desc}</div><div class="url">${r.slug}</div></div>`;
  }).join("");
  results.innerHTML = html;
  count.textContent = `Found ${matches.length} page${matches.length !== 1 ? "s" : ""} for "${q}"`;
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
print("✅ search.html written")

# ── 3. style.css ───────────────────────────────────────────────────────────
css = """\
:root{
  --fg:#111111; --muted:#555555; --accent:#1f4e79; --accent2:#2e7d32;
  --border:#e0e0e0; --card:#f5f6f8; --ok:#2e7d32;
}
*{
  box-sizing:border-box; margin:0; padding:0;
}
body{
  font-family:'Inter',system-ui,sans-serif; line-height:1.7; color:var(--fg); background:#fff;
}
a{color:var(--accent); text-decoration:none;}
img{max-width:100%; display:block;}

/* Header */
.site-header{
  background:#fff; color:#fff; padding:0; position:sticky; top:0; z-index:100;
  border-bottom:1px solid var(--border);
}
.header-inner{
  max-width:1100px; margin:0 auto; padding:0 24px;
  display:flex; align-items:center; justify-content:space-between;
}
.logo{display:flex; align-items:center; gap:12px;}
.logo-icon{
  width:44px; height:44px; background:var(--accent); color:#fff;
  border-radius:10px; display:flex; align-items:center; justify-content:center;
  font-size:22px;
}
.logo h1{font-size:22px; font-weight:700; color:#111; margin:0; line-height:1.2;}
.logo span{font-size:12px; color:var(--muted); font-weight:500; letter-spacing:.5px;}
.site-nav{display:flex; gap:8px;}
.site-nav a{
  color:#111; font-size:14px; font-weight:600;
  padding:8px 14px; border-radius:8px; transition:background .2s;
}
.site-nav a:hover{background:#f0f0f0;}

/* Hero */
.hero{
  background: linear-gradient(135deg, #1f4e79 0%, #2e7d32 100%);
  color:#fff; padding:60px 0; text-align:center;
}
.hero-content{text-align:left; max-width:700px; margin:0 auto;}
.hero h1{font-size:42px; line-height:1.2; margin-bottom:16px; color:#fff;}
.hero p{font-size:18px; color:#e8eaf0; margin-bottom:24px;}
.hero-actions{display:flex; flex-wrap:wrap; gap:12px; justify-content:center;}
.btn{
  display:inline-block; padding:14px 28px; border-radius:8px;
  font-weight:700; font-size:16px; transition:transform .2s, box-shadow .2s;
}
.btn:hover{transform:translateY(-2px);}
.btn-primary{background:#2e7d32; color:#fff;}
.btn-primary:hover{box-shadow:0 4px 12px rgba(46,125,50,.3);}
.btn-secondary{background:#fff; color:#1f4e79; border:2px solid #1f4e79;}
.btn-secondary:hover{background:#f0f0f0;}

/* Container */
.container{max-width:1100px; margin:0 auto; padding:0 24px;}

/* Sections */
section{padding:48px 0; border-bottom:1px solid var(--border);}
.section-title{
  font-size:28px; color:#111; margin-bottom:24px; padding-bottom:12px;
  border-bottom:2px solid var(--accent);
}

/* Category grid */
.category-grid{
  display:grid; grid-template-columns:repeat(auto-fit, minmax(240px, 1fr)); gap:16px;
}
.category-card{
  background:#fff; border:1px solid var(--border); border-radius:12px;
  padding:20px; transition:transform .2s, box-shadow .2s;
}
.category-card:hover{transform:translateY(-3px); box-shadow:0 4px 12px rgba(0,0,0,.08);}
.card-icon{font-size:32px; margin-bottom:12px;}
.category-card h3{font-size:18px; margin-bottom:8px; color:#111;}
.category-card p{font-size:14px; color:var(--muted); margin-bottom:12px;}
.category-card a{color:var(--accent); font-weight:700; display:inline-block;}

/* Featured guides */
.featured-grid{
  display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:20px;
}
.featured-card{
  background:#fff; border:1px solid var(--border); border-radius:12px;
  padding:24px; transition:transform .2s, box-shadow .2s;
}
.featured-card:hover{transform:translateY(-3px); box-shadow:0 4px 12px rgba(0,0,0,.08);}
.featured-icon{font-size:40px; margin-bottom:12px;}
.featured-card h3{font-size:20px; margin-bottom:8px; color:#111;}
.featured-card p{font-size:15px; color:var(--muted); margin-bottom:12px;}
.featured-card a{color:var(--accent); font-weight:700; display:inline-block;}

/* Recent posts */
.post-grid{
  display:grid; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); gap:20px;
}
.post-card{
  background:#fff; border:1px solid var(--border); border-radius:12px;
  padding:20px; display:flex; gap:16px; align-items:center;
}
.post-thumb{
  width:60px; height:60px; border-radius:10px; background:#f0f0f0;
  display:flex; align-items:center; justify-content:center; font-size:24px;
}
.post-content{flex:1;}
.post-content h3{font-size:17px; margin-bottom:6px;}
.post-content p{font-size:14px; color:var(--muted); margin-bottom:10px;}
.post-content a{color:var(--accent); font-weight:700; display:inline-block;}

/* About */
.about{display:grid; grid-template-columns:1fr 1fr; gap:32px;}
.about-text h2{font-size:28px; color:#111; margin-bottom:16px;}
.about-text p{margin-bottom:12px; color:var(--muted);}
.about-stats{display:flex; gap:24px; margin-top:20px;}
.stat{display:flex; flex-direction:column; align-items:center; padding:16px; background:var(--card); border-radius:10px;}
.stat-number{font-size:32px; font-weight:700; color:#111;}
.stat-label{font-size:13px; color:var(--muted);}

/* CTA */
.cta-section{
  background:linear-gradient(135deg, #2e7d32 0%, #1b5e20 100%);
  color:#fff; border-radius:16px; padding:48px; text-align:center;
}
.cta-content h3{font-size:32px; margin-bottom:12px;}
.cta-content p{font-size:18px; color:#e8f5e9; margin-bottom:20px;}
.cta-section .btn-primary{background:#fff; color:#1b5e20;}

/* Footer */
.site-footer{
  background:#111; color:#fff; padding:48px 0 0; margin-top:48px;
}
.footer-inner{
  max-width:1100px; margin:0 auto; padding:0 24px;
  display:grid; grid-template-columns:2fr 1fr 1fr 1.5fr; gap:32px;
}
.footer-brand .logo h3{font-size:20px; margin:0 0 6px; color:#fff;}
.footer-brand .logo span{font-size:14px; color:#aaa; margin:0;}
.footer-links h4{font-size:16px; margin-bottom:12px; color:#fff;}
.footer-links ul{list-style:none;}
.footer-links li{margin-bottom:8px;}
.footer-links a:hover{color:#fff;}
.footer-newsletter h4{font-size:16px; margin-bottom:12px; color:#fff;}
.footer-newsletter p{font-size:14px; color:#aaa; margin-bottom:12px;}
.newsletter-form{display:flex; gap:8px;}
.newsletter-form input{
  flex:1; padding:12px 16px; border-radius:8px; border:none; font-size:14px;
}
.newsletter-form button{
  padding:12px 20px; border-radius:8px; background:var(--accent); color:#fff;
  font-weight:700; cursor:pointer; transition:background .2s;
}
.newsletter-form button:hover{background:#333;}
.footer-bottom{
  text-align:center; padding:20px 24px; font-size:13px; color:#777;
  border-top:1px solid #222; margin-top:32px;
}
@media(max-width:768px){
  .footer-inner{grid-template-columns:1fr 1fr; gap:24px;}
  .hero h1{font-size:30px;}
  .about{grid-template-columns:1fr;}
}
"""

with open(os.path.join(BASE, "style.css"), "w") as f:
    f.write(css)
print("✅ style.css written")

print("\\nDone! Now run: wrangler pages deploy content --project-name knox-demand")
