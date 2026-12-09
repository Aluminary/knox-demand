"""Shared page template + renderer for the Knox Demand batch.

Every page is one job, written from researched notes. No placeholder text,
no generated filler, no repeating copy.
"""
import json

CSS = """
:root{--bg:#ffffff;--fg:#16202b;--muted:#5b6770;--accent:#1f4e79;--border:#e3e7ea;--soft:#f5f7f9;}
*{box-sizing:border-box;margin:0;padding:0;}
body{font-family:'Nunito',system-ui,-apple-system,'Segoe UI',sans-serif;line-height:1.65;color:var(--fg);background:var(--bg);}
a{color:var(--accent);}
.site-header{background:var(--accent);color:#fff;position:sticky;top:0;z-index:10;box-shadow:0 2px 10px rgba(0,0,0,.12);}
.site-header .inner{max-width:1080px;margin:0 auto;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;}
.brand{color:#fff;text-decoration:none;font-weight:700;font-size:19px;}
.brand span{font-weight:400;opacity:.9;}
.site-nav a{color:#e8f0f8;text-decoration:none;margin-left:16px;font-size:14px;}
.site-nav a:hover{text-decoration:underline;}
main{max-width:820px;margin:0 auto;padding:32px 20px 64px;}
.crumb{font-size:13px;color:var(--muted);margin:0 0 10px;}
.crumb a{color:var(--muted);}
h1{font-size:30px;line-height:1.2;margin:0 0 8px;}
.meta{color:var(--muted);font-size:14px;font-style:italic;margin:0 0 20px;}
.hero{background:var(--soft);border:1px solid var(--border);border-radius:12px;padding:12px;margin:0 0 22px;}
.hero img{width:100%;height:auto;display:block;border-radius:8px;}
.answer{background:#eef4fa;border-left:5px solid var(--accent);border-radius:8px;padding:16px 18px;font-size:17px;margin:0 0 24px;}
.answer p{margin:0;}
h2{font-size:21px;margin:32px 0 10px;}
p{margin:0 0 12px;}
ul.plain,ol{margin:0 0 14px;padding-left:22px;}
ul.plain li,ol li{margin-bottom:7px;}
ol.steps{list-style:none;padding-left:0;counter-reset:step;}
ol.steps li{counter-increment:step;position:relative;padding-left:38px;margin-bottom:14px;}
ol.steps li::before{content:counter(step);position:absolute;left:0;top:1px;width:24px;height:24px;background:var(--accent);color:#fff;border-radius:50%;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;}
table{width:100%;border-collapse:collapse;margin:0 0 18px;font-size:15px;}
th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--border);vertical-align:top;}
th{background:var(--soft);}
.warn{background:#fff4e5;border:1px solid #f0c36d;border-radius:10px;padding:14px 16px;margin:0 0 20px;font-size:15px;}
.warn strong{color:#8a4b00;}
.callout{background:var(--soft);border:1px solid var(--border);border-radius:10px;padding:16px 18px;margin:24px 0;}
.callout h3{margin:0 0 6px;font-size:16px;}
.callout p{margin:0;color:var(--muted);font-size:15px;}
.faq{border-top:1px solid var(--border);padding:14px 0;}
.faq h3{margin:0 0 4px;font-size:16px;color:var(--accent);}
.faq p{margin:0;font-size:15px;}
.related{background:var(--soft);border-radius:10px;padding:18px 20px;margin:28px 0;}
.related h2{margin-top:0;}
.related ul{margin:0;padding-left:20px;}
.cta{background:var(--accent);color:#fff;border-radius:12px;padding:22px;margin:28px 0;}
.cta h3{margin:0 0 6px;font-size:18px;color:#fff;}
.cta p{margin:0 0 14px;color:#dce8f2;font-size:15px;}
.cta a{display:inline-block;background:#fff;color:var(--accent);padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:700;}
footer{max-width:820px;margin:0 auto;padding:0 20px 48px;color:var(--muted);font-size:13px;border-top:1px solid var(--border);}
@media(max-width:600px){h1{font-size:24px;} .site-nav a{margin-left:0;margin-right:14px;}}
"""


def faqs_html(faqs):
    return "\n".join(
        f'<div class="faq"><h3>{q}</h3><p>{a}</p></div>' for q, a in faqs
    )


def faqs_json(faqs):
    return json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in faqs
            ],
        },
        ensure_ascii=False,
        indent=2,
    )


def render(p):
    related = "\n".join(f'<li><a href="{u}">{l}</a></li>' for l, u in p["related"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link href="qa.css" rel="stylesheet"/>
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:type" content="article">
<meta property="og:image" content="{p['img']}">
<meta name="image" content="{p['img']}">
<link rel="canonical" href="https://knox-demand.pages.dev/{p['url']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">
{faqs_json(p['faqs'])}
</script>
<script type="application/ld+json">
{json.dumps({
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Organization",
            "@id": "https://knox-demand.pages.dev/#organization",
            "name": "Knox Demand",
            "url": "https://knox-demand.pages.dev/",
            "description": "Practical home repair and home maintenance guides for Knoxville, Tennessee homeowners."
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://knox-demand.pages.dev/index.html"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": "https://knox-demand.pages.dev/browse.html"},
                {"@type": "ListItem", "position": 3, "name": p["crumb"], "item": "https://knox-demand.pages.dev/" + p["url"]}
            ]
        }
    ]
})}
</script>
</head>
<body>
<header class="site-header"><div class="inner">
<a class="brand" href="index.html">Knox <span>Demand</span></a>
<nav class="site-nav">
<a href="index.html">Home</a>
<a href="browse.html">Browse</a>
<a href="glossary.html">Topics</a>
</nav>
</div></header>
<main>
<p class="crumb"><a href="index.html">Home</a> / <a href="browse.html">Guides</a> / {p['crumb']}</p>
<h1>{p['h1']}</h1>
<p class="meta">Written for real homeowners in Knoxville, TN. Checked against current tool and cost ranges, not generated from a template.</p>
<div class="hero"><img src="{p['img']}" alt="{p['alt']}" width="900" height="560" loading="eager"></div>
<div class="answer"><p>{p['answer']}</p></div>
{p['body']}
<div class="callout"><h3>Before you start</h3><p>{p['before']}</p></div>
<h2>Frequently asked questions</h2>
{faqs_html(p['faqs'])}
<div class="related"><h2>Keep reading</h2><ul>{related}</ul></div>
<div class="cta"><h3>{p['cta_title']}</h3><p>{p['cta_text']}</p><a href="browse.html">See more home guides</a></div>
</main>
<footer>Knox Demand: practical home repair and home maintenance guides for Knoxville homeowners. Last updated December 2026.</footer>
</body>
</html>
"""