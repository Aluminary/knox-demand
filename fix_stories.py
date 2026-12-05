import os, re

stories = {
    "page500-story-home-journey.html.html": {
        "title": "The Story of My Home: How Small Repairs Added Up to a Better Place to Live",
        "img": "img-home-repair.jpg",
        "alt": "A well-maintained home interior — Knox Demand",
        "intro": "When I bought my house, the to-do list felt endless. A dripping faucet here, a sticking door there, and a few small things that had been put off for years. What I learned is that you don't fix a home all at once — you fix it a piece at a time, and the small wins add up fast.",
        "causes": [
            "Small repairs tend to pile up because each one feels minor on its own.",
            "Waiting for the right time or the right weekend often means it keeps happening.",
            "Not knowing where to start makes the whole job feel bigger than it is.",
        ],
        "steps": [
            "Start with the things that annoy you most but are cheap to fix — a dripping faucet, a sticking door, a loose handle.",
            "Tackle one item at a time and finish it; finishing builds momentum.",
            "Keep a simple list and check off what you do so you can see progress.",
            "Call a pro for anything involving gas, major electrical, or structural work.",
            "Celebrate the small fixes — a quieter home and a smoother daily routine is worth a lot.",
        ],
        "quick": "Pick the one annoying thing you can fix this week and just do it. Momentum beats a perfect plan.",
        "faq": [
            ("How do I start fixing up a home I just moved into?", "Make a list of annoyances, fix the cheap and quick ones first, and tackle the bigger projects on their own schedule."),
            ("Should I fix everything myself?", "Fix what you're comfortable with and safe to do; call a pro for gas, major electrical, and structural work."),
            ("How long does it take to make a home feel cared for?", "It varies, but consistent small fixes make a noticeable difference quickly."),
        ],
    },
    "page501-story-home-fixes-planting.html.html": {
        "title": "From Leaky Pipes to Lush Lawns: My Home Repair and Planting Journey",
        "img": "img-wooden-deck.jpg",
        "alt": "A maintained outdoor home space — Knox Demand",
        "intro": "I started with a few leaky pipes and a yard that needed real work. Over time, fixing the house and improving the yard became one project. The plumbing fixes made the house more reliable, and the planting and yard work made it a place I actually wanted to spend time in.",
        "causes": [
            "Leaks and drainage issues often go unnoticed until they cause bigger problems.",
            "A yard needs steady care — watering, planting, and basic upkeep — not a one-time fix.",
            "Connecting home repairs with outdoor improvements makes the whole place feel complete.",
        ],
        "steps": [
            "Fix the leaks and drainage first so the yard and house are stable.",
            "Start planting with easy, climate-appropriate plants and give them consistent water.",
            "Improve soil and drainage where needed so plants thrive.",
            "Keep up routine maintenance on both the house and the yard.",
            "Work on it in stages so it stays manageable.",
        ],
        "quick": "Fix the leaks before planting — a healthy yard starts with a reliable home.",
        "faq": [
            ("How do I start fixing leaks and improving my yard together?", "Stabilize the house first with leak and drainage fixes, then improve the yard in stages."),
            ("What plants are easiest for beginners?", "Hardy, climate-appropriate plants that match your soil and light conditions; start with a few easy wins."),
            ("How do I keep up maintenance on both?", "Make a simple routine and work in small, consistent sessions rather than big overwhelmed pushbacks."),
        ],
    },
}

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))

for fn, s in stories.items():
    faq_schema = '{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + ",".join(
        f'{{"@type":"Question","name":"{esc(q)}","acceptedAnswer":{{"@type":"Answer","text":"{esc(a)}"}}}}' for q, a in s["faq"]
    ) + ']}'
    causes = "".join(f"<li>{esc(c)}</li>" for c in s["causes"])
    steps = "".join(f"<li>{esc(x)}</li>" for x in s["steps"])
    faqh = "".join(f'<div class="faq-q">{esc(q)}</div><div class="faq-a">{esc(a)}</div>' for q, a in s["faq"])
    html_out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(s['title'])}</title>
<meta name="description" content="A real home repair and improvement story from a Knoxville homeowner. Practical lessons on fixing and improving a home.">
<meta property="og:title" content="{esc(s['title'])}">
<meta property="og:description" content="A real home repair and improvement story from a Knoxville homeowner.">
<meta property="og:type" content="article">
<meta name="image" content="{s['img']}" />
<meta property="og:image" content="{s['img']}" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  :root{{--bg:#ffffff;--fg:#111111;--muted:#555555;--accent:#1f4e79;--border:#e0e0e0;--bg-light:#f4f4f5;}}
  *{{box-sizing:border-box;margin:0;padding:0;}}
  body{{font-family:'Nunito','Fredoka',system-ui,sans-serif;line-height:1.65;color:var(--fg);background:var(--bg);}}
  a{{color:var(--accent);}}
  .site-header{{color:#fff;background:var(--accent);position:sticky;top:0;z-index:100;box-shadow:0 2px 12px rgba(0,0,0,.12);}}
  .site-header .inner{{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;max-width:1100px;margin:0 auto;}}
  .site-header .brand{{font-size:19px;font-weight:700;color:#fff;text-decoration:none;}}
  main{{max-width:820px;margin:0 auto;padding:32px 20px 60px;}}
  h1{{font-size:28px;line-height:1.25;margin-bottom:12px;}}
  .meta{{color:var(--muted);font-size:13px;font-style:italic;margin-bottom:18px;}}
  .answer{{font-size:17px;line-height:1.7;margin-bottom:16px;}}
  .hero{{background:#f8f9fa;border:1px solid var(--border);border-radius:10px;padding:16px;margin:18px 0;text-align:center;}}
  .hero img{{max-width:100%;height:auto;border-radius:8px;}}
  ul.plain{{list-style:disc;padding-left:22px;margin-bottom:12px;}}
  ul.plain li{{margin-bottom:6px;}}
  ol.steps{{list-style:none;counter-reset:step;margin:12px 0 18px;}}
  ol.steps li{{counter-increment:step;margin-bottom:12px;padding-left:34px;position:relative;}}
  ol.steps li::before{{content:counter(step);position:absolute;left:0;top:0;width:22px;height:22px;background:var(--accent);color:#fff;border-radius:50%;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;}}
  .cta{{background:var(--bg-light);border:1px solid var(--border);border-radius:10px;padding:18px;margin:20px 0;}}
  .faq-q{{font-weight:600;color:var(--accent);font-size:15px;margin-bottom:6px;}}
  .faq-a{{font-size:15px;margin-bottom:10px;}}
  .site-nav{{margin:24px 0;padding-top:18px;border-top:1px solid var(--border);display:flex;gap:16px;flex-wrap:wrap;}}
  footer{{max-width:820px;margin:40px auto 0;border-top:1px solid var(--border);padding:16px 20px 40px;font-size:13px;color:var(--muted);}}
</style>
<script type="application/ld+json">{faq_schema}</script>
</head>
<body>
<header class="site-header"><div class="inner"><a class="brand" href="index.html">Knox <span>Demand</span></a></div></header>
<main>
<h1>{esc(s['title'])}</h1>
<p class="meta">A real homeowner story from Knoxville.</p>
<div class="hero"><img src="{s['img']}" alt="{esc(s['alt'])}" width="900" /></div>
<div class="answer"><p>{esc(s['intro'])}</p></div>
<h2>Why It Happened</h2>
<ul class="plain">{causes}</ul>
<h2>How I Tackled It</h2>
<ol class="steps">{steps}</ol>
<div class="cta"><h3>The Takeaway</h3><p>{esc(s['quick'])}</p></div>
<h2>Common Questions</h2>
{faqh}
<div class="cta"><h3>Ready to Fix It?</h3><p>Start with the steps above, and call a licensed professional for gas, electrical, structural, or major plumbing work.</p><a href="index.html">Browse All Home Repairs</a></div>
<nav class="site-nav"><a href="index.html">Home</a><a href="index.html">Fixes by Topic</a></nav>
</main>
<footer>Knox Demand — practical home repair guides for Knoxville homeowners.</footer>
</body>
</html>"""
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(html_out)
    clean = fn.replace('.html.html', '.html')
    with open(clean, 'w', encoding='utf-8') as f:
        f.write(html_out)
    print("Wrote", fn, "and", clean)

print("Done")
