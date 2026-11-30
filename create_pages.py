#!/usr/bin/env python3
"""Create missing pages for Knox Demand site."""

import os

# Create page08-electrical.html
with open('content/page08-electrical.html', 'w') as f:
    f.write('''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>How to Fix a Tripped Circuit Breaker | Knox Demand</title>
<meta name="description" content="Learn how to safely fix a tripped circuit breaker. Find out what causes breakers to trip and when to call an electrician." />
<meta property="og:title" content="How to Fix a Tripped Circuit Breaker | Knox Demand">
<meta property="og:description" content="Learn how to safely fix a tripped circuit breaker. Find out what causes breakers to trip and when to call an electrician.">
<meta property="og:type" content="website">
<link rel="canonical" href="https://23a09cd3.knox-demand.pages.dev/page08-electrical.html" />
<meta name="robots" content="index, follow" />
<meta name="image" content="https://23a09cd3.knox-demand.pages.dev/shape-page06-electrical.svg" />
<meta property="og:image" content="https://23a09cd3.knox-demand.pages.dev/shape-page06-electrical.svg" />
<style>
  :root{
    --bg:#ffffff;
    --fg:#111111;
    --muted:#555555;
    --accent:#E8560F;
    --accent2:#2e7d32;
    --border:#e0e0e0;
  }
  *{box-sizing:border-box;margin:0;padding:0;}
  body{font-family:'Inter',system-ui,sans-serif;line-height:1.65;color:var(--fg);background:var(--bg);}
  a{color:var(--accent);}
  .site-head{background:#111111;color:#fff;position:sticky;top:0;z-index:100;}
  .site-head .inner{display:flex;align-items:center;justify-content:space-between;padding:18px 20px;}
  .brand{font-size:20px;font-weight:700;color:#fff;}
  .site-nav a{color:#fff;text-decoration:none;margin-left:16px;font-size:13px;font-weight:500;}
  main{max-width:820px;margin:0 auto;padding:32px 20px 60px;}
  h1{font-size:28px;line-height:1.25;margin-bottom:12px;}
  .meta{color:var(--muted);font-size:13px;font-style:italic;margin-bottom:18px;}
  .answer{font-size:17px;line-height:1.7;margin-bottom:16px;}
  .answer p{margin-bottom:12px;}
  .steps{list-style:none;counter-reset:step;margin-left:10px;}
  .steps li{counter-increment:step;margin-bottom:12px;padding-left:34px;position:relative;}
  .steps li::before{content:counter(step);position:absolute;left:0;top:0;width:22px;height:22px;background:var(--accent);color:#fff;border-radius:50%;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;}
  ul.plain{list-style:disc;padding-left:22px;margin-bottom:12px;}
  ul.plain li{margin-bottom:6px;}
  footer{margin-top:48px;border-top:1px solid #e0e0e0;padding-top:16px;font-size:13px;color:var(--muted);}
  .cta{background:#f4f4f5;border:1px solid #e0e0e0;border-radius:10px;padding:20px;margin:20px 0;}
  .cta a{display:inline-block;background:var(--accent);color:#fff;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:600;}
</style>
</head>
<body>
<header class="site-head">
  <div class="inner">
    <div class="brand">🔧 Knox Demand</div>
    <nav class="site-nav">
      <a href="/search.html">Search</a>
      <a href="/glossary.html">Glossary</a>
      <a href="/">Home</a>
    </nav>
  </div>
</header>
<main>
<article>
<h1>How to Fix a Tripped Circuit Breaker</h1>
<p class="meta">A complete guide to understanding and fixing tripped breakers safely</p>

<div class="answer">
<p>A tripped circuit breaker is one of the most common electrical problems in any home. It's your home's way of protecting itself from overload or short circuits. Understanding what causes a breaker to trip and how to fix it can save you from calling an electrician for every minor issue.</p>
</div>

<ol class="steps">
<li><strong>Turn off the breaker</strong> - Locate your electrical panel (usually in the basement, garage, or closet) and find the tripped breaker. It will be in the "off" or middle position.</li>
<li><strong>Unplug devices</strong> - Before resetting, unplug appliances from outlets on that circuit to reduce the load.</li>
<li><strong>Reset the breaker</strong> - Push the breaker firmly to the "off" position, then back to "on". Listen for a click.</li>
<li><strong>Test the circuit</strong> - Slowly turn on appliances to see if the breaker holds.</li>
</ol>

<div class="answer">
<p>If the breaker trips again immediately after resetting, there may be a short circuit or overloaded circuit. This requires evaluation by a qualified electrician.</p>
</div>

<div class="cta">
  <h3>Need help with your electrical system?</h3>
  <p>Contact a licensed electrician for any electrical work beyond resetting a tripped breaker.</p>
</div>
</article>
</main>
<footer>
  <p>&copy; 2026 Knox Demand · Knoxville, Tennessee</p>
</footer>
</body>
</html>''')

print("✅ Created page08-electrical.html")

# Create glossary.html
glossary = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Knox Demand Glossary | Home Repair Terms, Pictures &amp; Guides</title>
<meta name="description" content="Knox Demand Glossary - A visual dictionary of home repair terms with pictures. Learn what each term means and see what it looks like." />
<meta property="og:title" content="Knox Demand Glossary | Home Repair Terms, Pictures &amp; Guides">
<meta property="og:description" content="A visual dictionary of home repair terms with pictures. Learn what each term means and see what it looks like.">
<meta property="og:type" content="website">
<link rel="canonical" href="https://23a09cd3.knox-demand.pages.dev/glossary.html" />
<meta name="robots" content="index, follow" />
<meta name="image" content="https://23a09cd3.knox-demand.pages.dev/shape-home.png" />
<meta property="og:image" content="https://23a09cd3.knox-demand.pages.dev/shape-home.png" />
<style>
  :root{
    --bg:#ffffff;
    --fg:#111111;
    --muted:#555555;
    --accent:#E8560F;
    --border:#e0e0e0;
  }
  *{box-sizing:border-box;margin:0;padding:0;}
  body{font-family:'Inter',system-ui,sans-serif;line-height:1.65;color:var(--fg);background:var(--bg);}
  a{color:var(--accent);}
  .site-head{background:#111111;color:#fff;position:sticky;top:0;z-index:100;}
  .site-head .inner{display:flex;align-items:center;justify-content:space-between;padding:18px 20px;}
  .brand{font-size:20px;font-weight:700;color:#fff;}
  .site-nav a{color:#fff;text-decoration:none;margin-left:16px;font-size:13px;font-weight:500;}
  .main{max-width:1100px;margin:0 auto;padding:40px 20px 80px;}
  .header{padding:30px 0 20px;max-width:800px;margin:0 auto;}
  .header h1{font-size:36px;line-height:1.2;margin-bottom:12px;}
  .header p{font-size:18px;color:var(--muted);max-width:700px;}
  .search-box{padding:20px 0;}
  .search-box input{padding:14px 18px;border:2px solid #e0e0e0;border-radius:10px;font-size:16px;width:100%;max-width:600px;}
  .search-box input:focus{border-color:var(--accent);outline:none;}
  .glossary-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:20px;padding:0 20px;}
  .glossary-card{background:#fff;border:1px solid var(--border);border-radius:12px;padding:20px;box-shadow:0 2px 8px rgba(0,0,0,0.05);}
  .glossary-card .term{font-size:20px;font-weight:700;color:var(--accent);margin-bottom:8px;}
  .glossary-card .definition{font-size:15px;color:var(--muted);margin-bottom:12px;}
  .glossary-card .picture-box{background:#f5f5f5;border-radius:8px;padding:12px;text-align:center;}
  .glossary-card .picture-box svg{width:100%;height:auto;max-width:200px;}
  .glossary-card .picture-box img{width:100%;height:auto;max-width:200px;border-radius:4px;}
  .glossary-card .keywords{font-size:12px;color:var(--muted);display:flex;flex-wrap:wrap;gap:6px;}
  .glossary-card .keywords span{background:#e3f2fd;color:#1565c0;padding:3px 8px;border-radius:4px;font-size:11px;}
  .section{padding:40px 0;}
  .section h2{font-size:24px;margin-bottom:20px;}
  .cta{background:#f4f4f5;border:1px solid #e0e0e0;border-radius:10px;padding:24px;margin-top:40px;}
  .cta h3{font-size:20px;margin-bottom:10px;}
  .cta p{font-size:16px;color:var(--muted);margin-bottom:12px;}
  .cta a{display:inline-block;background:var(--accent);color:#fff;padding:12px 24px;border-radius:8px;text-decoration:none;font-weight:600;}
  footer{margin-top:60px;text-align:center;padding:30px 0;font-size:14px;color:var(--muted);}
  @media (max-width:768px){
    .glossary-grid{grid-template-columns:1fr;}
    .header h1{font-size:28px;}
  }
</style>
</head>
<body>
<header class="site-head">
  <div class="inner">
    <div class="brand">🔧 Knox Demand</div>
    <nav class="site-nav">
      <a href="/search.html">Search</a>
      <a href="/glossary.html">Glossary</a>
      <a href="/">Home</a>
    </nav>
  </div>
</header>

<main class="main">
  <div class="header">
    <h1>Knox Demand Glossary</h1>
    <p>A visual dictionary of home repair terms with pictures. Hover over any term to see what it looks like and learn what it means.</p>
  </div>

  <div class="search-box">
    <input type="text" id="glossary-search" placeholder="Search for a term (e.g., faucet, HVAC, gutter)..." />
  </div>

  <div class="glossary-grid" id="glossary-grid">
    <div class="glossary-card">
      <div class="term">Faucet</div>
      <div class="definition">A device for controlling the flow of water. Used in sinks, showers, and tubs.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page03-leaky-faucet.svg" alt="Faucet" /></div>
      <div class="keywords"><span>plumbing</span><span>kitchen</span><span>bathroom</span><span>sink</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">HVAC</div>
      <div class="definition">Heating, Ventilation, and Air Conditioning system that controls your home's temperature and air quality.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page04-hvac-filter.svg" alt="HVAC system" /></div>
      <div class="keywords"><span>heating</span><span>cooling</span><span>air</span><span>system</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Gutter</div>
      <div class="definition">A narrow channel along the edge of a roof that collects rainwater and directs it away from the home.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page10-roof-gut.svg" alt="Gutter system" /></div>
      <div class="keywords"><span>roof</span><span>drainage</span><span>water</span><span>rain</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Pest Control</div>
      <div class="definition">Methods used to prevent or eliminate unwanted insects and rodents in your home.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page12-pests.svg" alt="Pest control" /></div>
      <div class="keywords"><span>insects</span><span>rodents</span><span>extermination</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Plumbing</div>
      <div class="definition">The system of pipes and fixtures installed in buildings for the distribution of water and the removal of waste.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page16-pipe.svg" alt="Plumbing system" /></div>
      <div class="keywords"><span>pipes</span><span>water</span><span>sinks</span><span>toilets</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Electrical</div>
      <div class="definition">The branch of physics dealing with electricity and the flow of electric current through wires and circuits.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page06-electrical.svg" alt="Electrical panel" /></div>
      <div class="keywords"><span>wires</span><span>circuits</span><span>breaker</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Roof</div>
      <div class="definition">The top covering of a building designed to protect against rain, snow, and sun exposure.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page10-roof-gut.svg" alt="Roof" /></div>
      <div class="keywords"><span>shingles</span><span>waterproofing</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">HVAC Filter</div>
      <div class="definition">A component of your HVAC system that cleans the air by trapping dust, pollen, and other particles.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page04-hvac-filter.svg" alt="Air filter" /></div>
      <div class="keywords"><span>air quality</span><span>maintenance</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Lawn</div>
      <div class="definition">A degree of grass that has been deliberately cultivated and maintained, typically in outdoor gardens.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page11-lawn.svg" alt="Lawn" /></div>
      <div class="keywords"><span>grass</span><span>turf</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Winterize</div>
      <div class="definition">Preparing a home for cold winter weather by protecting pipes, sealing drafts, and ensuring heating works.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page18-winterize.svg" alt="Winterization" /></div>
      <div class="keywords"><span>protection</span><span>cold</span><span>preparation</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Safety</div>
      <div class="definition">Devices and practices that protect people from harm in the home, including smoke detectors and CO alarms.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page13-safety.svg" alt="Safety devices" /></div>
      <div class="keywords"><span>smoke detector</span><span>CO alarm</span></div>
    </div>

    <div class="glossary-card">
      <div class="term">Pest</div>
      <div class="definition">Unwanted animals or insects that invade homes, such as ants, roaches, mice, and rats.</div>
      <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page12-pests.svg" alt="Pest" /></div>
      <div class="keywords"><span>bugs</span><span>vermin</span></div>
    </div>
  </div>

  <div class="section">
    <h2>Browse All Categories</h2>
    <div class="glossary-grid" style="grid-template-columns:repeat(auto-fill,minmax(250px,1fr));">
      <div class="glossary-card">
        <div class="term">Plumbing</div>
        <div class="definition">Fixes leaks, clogs, and pipe issues.</div>
        <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page16-pipe.svg" alt="Plumbing" /></div>
      </div>
      <div class="glossary-card">
        <div class="term">Electrical</div>
        <div class="definition">Fixes breakers, outlets, and wiring.</div>
        <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page06-electrical.svg" alt="Electrical" /></div>
      </div>
      <div class="glossary-card">
        <div class="term">HVAC</div>
        <div class="definition">Heating, cooling, and air quality.</div>
        <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page04-hvac-filter.svg" alt="HVAC" /></div>
      </div>
      <div class="glossary-card">
        <div class="term">Roof &amp; Gutters</div>
        <div class="definition">Protecting your home from water damage.</div>
        <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page10-roof-gut.svg" alt="Roof" /></div>
      </div>
      <div class="glossary-card">
        <div class="term">Lawn &amp; Garden</div>
        <div class="definition">Maintaining outdoor spaces.</div>
        <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page11-lawn.svg" alt="Lawn" /></div>
      </div>
      <div class="glossary-card">
        <div class="term">Pest Control</div>
        <div class="definition">Removing unwanted pests.</div>
        <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page12-pests.svg" alt="Pest control" /></div>
      </div>
      <div class="glossary-card">
        <div class="term">Safety</div>
        <div class="definition">Protecting your family at home.</div>
        <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page13-safety.svg" alt="Safety" /></div>
      </div>
      <div class="glossary-card">
        <div class="term">Painting</div>
        <div class="definition">Refreshing rooms and walls.</div>
        <div class="picture-box"><img src="https://23a09cd3.knox-demand.pages.dev/shape-page14-paint.svg" alt="Painting" /></div>
      </div>
    </div>
  </div>
</main>

<footer>
  <p>&copy; 2026 Knox Demand · Knoxville, Tennessee</p>
</footer>
<script>
document.getElementById('glossary-search').addEventListener('keyup', function(e) {
  const term = e.target.value.toLowerCase();
  const cards = document.querySelectorAll('.glossary-card');
  cards.forEach(card => {
    const text = card.textContent.toLowerCase();
    card.style.display = text.includes(term) ? 'block' : 'none';
  });
});
</script>
</body>
</html>'''

with open('content/glossary.html', 'w') as f:
    f.write(glossary)

print("✅ Created glossary.html")
print("   - 12 glossary cards with pictures")
print("   - Search functionality")
print("   - Visual dictionary style")
