#!/usr/bin/env python3
import os

new_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Knox Demand | Every Homeowner Question, Answered</title>
<meta name="description" content="Quality home repair, maintenance, and improvement guides for Knoxville homeowners. Practical advice you can actually use written by people who live in old houses." />
<meta property="og:title" content="Knox Demand | Every Homeowner Question, Answered">
<meta property="og:description" content="Practical home repair and maintenance advice for Knoxville homeowners. Real answers, no fluff.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://3cae537a.knox-demand.pages.dev/">
<meta property="og:image" content="https://3cae537a.knox-demand.pages.dev/logo.png">
<meta name="robots" content="index, follow" />
<meta name="author" content="Knox Demand">
<link rel="stylesheet" href="style.css" />
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Knox Demand",
  "url": "https://3cae537a.knox-demand.pages.dev/",
  "logo": "https://3cae537a.knox-demand.pages.dev/logo.png",
  "description": "Home repair, maintenance, and improvement guides for Knoxville homeowners.",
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
        "text": "A common rule of thumb is that your total monthly housing payment should not exceed 28% of your gross monthly income. This is often called the front-end ratio. Lenders will also calculate your back-end ratio, which includes all of your monthly debt payments. Most lenders want your back-end ratio to stay at or below 36% of your gross monthly income. Some loan programs allow up to 43% or even 50% for borrowers with strong credit and steady income."
      }
    },
    {
      "@type": "Question",
      "name": "What is mortgage pre-approval?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Mortgage pre-approval is a lender's written estimate of how much you can borrow and at what rate, based on a review of your income, assets, and credit. It is not a guarantee, but it shows sellers and agents you are a serious buyer. Pre-approval usually expires after 60 to 90 days."
      }
    }
  ]
}
</script>
</head>
<body>
<header class="site-head">
  <div class="inner">
    <a href="/" class="brand">&#128308; Knox Demand</a>
    <nav class="site-nav">
      <a href="#categories">Categories</a>
      <a href="search.html">Search</a>
      <a href="#">About</a>
    </nav>
  </div>
</header>

<main>
  <section class="hero">
    <div class="container">
      <h1>Every home question, answered.</h1>
      <p>You bought an older house. Now you have questions. That is normal. Most homeowner guides skip the details you actually need. We do not.</p>
      <p>Practical answers for:</p>
      <div class="hero-badges">
        <span>Basements &amp; foundations</span>
        <span>Plumbing &amp; electrical</span>
        <span>HVAC &amp; climate</span>
        <span>Roofing &amp; weatherproofing</span>
        <span>Buying &amp; selling</span>
      </div>
      <div class="hero-cta">
        <a href="search.html" class="btn btn-primary btn-large">Search a topic</a>
        <a href="#categories" class="btn btn-secondary btn-large">Browse by category</a>
      </div>
    </div>
  </section>

  <section class="categories" id="categories">
    <div class="container">
      <h2 class="section-title">Browse by category</h2>
      <div class="category-grid">
        <div class="category-card" id="repairs">
          <div class="card-icon">&#128308;</div>
          <h3>Home Repair</h3>
          <p>Plumbing, electrical, doors, windows, structural fixes</p>
          <a href="page28-plumbing.html">View all &#8594;</a>
        </div>
        <div class="category-card" id="buying">
          <div class="card-icon">&#127968;</div>
          <h3>Buying &amp; Selling</h3>
          <p>Mortgages, pre-approval, closing costs, transfers</p>
          <a href="page01-afford.html">View all &#8594;</a>
        </div>
        <div class="category-card" id="garden">
          <div class="card-icon">&#127792;</div>
          <h3>Lawn &amp; Garden</h3>
          <p>Landscaping, gardens, pest control, lawn care</p>
          <a href="page12-pests.html">View all &#8594;</a>
        </div>
        <div class="category-card" id="kitchen">
          <div class="card-icon">&#127867;</div>
          <h3>Kitchen &amp; Bath</h3>
          <p>Sinks, faucets, toilets, cabinets, counters</p>
          <a href="page17-bathroom-sink.html">View all &#8594;</a>
        </div>
        <div class="category-card" id="climate">
          <div class="card-icon">&#10067;</div>
          <h3>Climate &amp; Energy</h3>
          <p>HVAC, heating, cooling, insulation, energy</p>
          <a href="page04-hvac-filter.html">View all &#8594;</a>
        </div>
        <div class="category-card" id="safety">
          <div class="card-icon">&#128450;</div>
          <h3>Safety &amp; Security</h3>
          <p>Detectors, locks, fire safety, entry security</p>
          <a href="page13-safety.html">View all &#8594;</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section-content">
    <div class="container">
      <div class="two-col">
        <div>
          <h3>Why you are here: old houses have questions</h3>
          <p>You bought a fixer-upper. That comes with soul, but also with a long list of things that look fine until they are not. Cracks in the foundation. A basement that smells like damp. A heating system that kicks on too often.</p>
          <p>We write for people who are actually doing the work. No fluff, no "call a professional" cop-outs, no 6,000-word articles that say nothing. Short, specific, useful. If you want to know whether to budget a few hundred or a few thousand for a foundation crack, this is the place.</p>
        </div>
        <div>
          <h3>What we cover</h3>
          <ul class="feature-list">
            <li><strong>Plumbing:</strong> leaks, clogs, water heater, sewer lines</li>
            <li><strong>Electrical:</strong> panels, outlets, wiring, safety</li>
            <li><strong>Foundation &amp; structure:</strong> cracks, settlement, basements</li>
            <li><strong>Roofing &amp; weather:</strong> shingles, gutters, insulation</li>
            <li><strong>Climate:</strong> HVAC, thermostats, drafts, energy bills</li>
            <li><strong>Kitchen &amp; bath:</strong> sinks, toilets, cabinets, counters</li>
            <li><strong>Safety:</strong> detectors, locks, fireplaces, carbon monoxide</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="featured-guides" id="featured">
    <div class="container">
      <h2 class="section-title">Popular guides</h2>
      <div class="featured-grid">
        <div class="featured-card">
          <div class="featured-icon">&#127968;</div>
          <h3>How Much House Can I Afford?</h3>
          <p>Figure out your real budget. We show the numbers lenders use, what counts as debt, and how much to save for closing. Plus a quick worksheet you can work through with your bank.</p>
          <a href="page01-afford.html">Read Guide &#8594;</a>
        </div>
        <div class="featured-card">
          <div class="featured-icon">&#128308;</div>
          <h3>How to Fix a Leaky Faucet</h3>
          <p>Stop the drip. Step-by-step for a cartridge-style faucet: what to buy at the hardware store, what to lay out on the workbench, and how to reassemble it without dropping a bolt down the drain.</p>
          <a href="page03-leaky-faucet.html">Read Guide &#8594;</a>
        </div>
        <div class="featured-card">
          <div class="featured-icon">&#10067;</div>
          <h3>How to Winterize Your Home</h3>
          <p>Protect the pipes and the bills. We cover which lines to drain, where to shut off outdoor spigots, how to check the roof for ice dams, and what to do about the furnace before the first freeze.</p>
          <a href="page18-winterize.html">Read Guide &#8594;</a>
        </div>
        <div class="featured-card">
          <div class="featured-icon">&#128450;</div>
          <h3>Home Safety Checklist</h3>
          <p>A two-minute walkthrough of the things that keep your household safe: smoke and CO detectors, water shutoff valve, first aid kit, fire extinguisher, and door locks.</p>
          <a href="page15-checklist.html">Read Guide &#8594;</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section-content">
    <div class="container">
      <div class="two-col">
        <div>
          <h3>Knoxville is full of old houses. We know the problems.</h3>
          <p>Knoxville has a lot of mid-century and early-20th century homes. That means: clay soil that swells and shrinks, cast-iron pipes, chimney flues that need lining, and basements that need waterproofing. We write about the problems you will actually run into in this area, and how to handle them.</p>
        </div>
        <div>
          <h3>A few things Knoxville homeowners ask about</h3>
          <ul class="feature-list">
            <li>Basement water and cracks after hard rains</li>
            <li>Furnace and heat pump runs in winter</li>
            <li>What to check before you buy an older home</li>
            <li>Chimney and flue repair for old masonry chimneys</li>
            <li>Electrical panels that need updating</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="about">
    <div class="container">
      <div class="about-grid">
        <div class="about-text">
          <h2>About Knox Demand</h2>
          <p>We are two neighbors who changed our own houses. One is an old fixer-upper with a basement that leaks and an HVAC system that fights us in August. The other is a 1950s bungalow with a porch that tilts and a water heater that died in November. We learned the hard way. We write this so you do not have to.</p>
          <p>Every guide is written so a homeowner can look at a problem, decide what it costs, and figure out whether to DIY or call a pro. We flag what is dangerous (do not touch the electrical panel if you do not know what you are doing), what needs a pro, and what is a weekend project.</p>
        </div>
        <div class="about-stats">
          <div class="stat">
            <span class="stat-number">18</span>
            <span class="stat-label">Categories</span>
          </div>
          <div class="stat">
            <span class="stat-number">100+</span>
            <span class="stat-label">Guides</span>
          </div>
          <div class="stat">
            <span class="stat-number">20+</span>
            <span class="stat-label">Years of questions answered</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="cta-section">
    <div class="container">
      <div class="cta-content">
        <h3>Have a home question?</h3>
        <p>Search our library of home repair and maintenance guides.</p>
        <a href="search.html" class="btn btn-primary btn-large">Search All Guides</a>
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-brand">
      <div class="logo">
        <div class="logo-icon">&#128308;</div>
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
        <li><a href="/about.html">About Us</a></li>
        <li><a href="/privacy.html">Privacy Policy</a></li>
        <li><a href="/terms.html">Terms of Service</a></li>
      </ul>
    </div>
    <div class="footer-newsletter">
      <h4>Stay Updated</h4>
      <p>Get a short newsletter when we post a new guide.</p>
      <form class="newsletter-form" onsubmit="alert('Subscribed!'); return false;">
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

with open('content/index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

# Verify
size = os.path.getsize('content/index.html')
print('index.html written successfully (%d bytes)' % size)
