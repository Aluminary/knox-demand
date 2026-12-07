#!/usr/bin/env python3
"""Write the site-wide QA files: typography/accessibility CSS, 404, robots,
sitemap, and Cloudflare caching headers."""
import json
import re
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
HOST = "https://knox-demand.pages.dev"
TODAY = "2026-12-07"

QA_CSS = """
/* Page-quality pass: consistent type, spacing, and keyboard access. */
.skip-link{position:absolute;left:-9999px;top:0;z-index:9999;background:#1f4e79;color:#fff;padding:12px 16px;border-radius:0 0 8px 0;font-weight:700;}
.skip-link:focus{left:0;}
:focus-visible{outline:3px solid #1f4e79;outline-offset:3px;}
[id]{scroll-margin-top:90px;}
body{font-family:'Nunito',system-ui,-apple-system,'Segoe UI',sans-serif;line-height:1.65;}
h1,h2,h3,h4{font-family:'Fredoka','Nunito',system-ui,sans-serif;line-height:1.2;}
h1{font-size:clamp(1.75rem,4vw,2.25rem);margin:0 0 .6rem;}
h2{font-size:clamp(1.35rem,2.5vw,1.65rem);margin:2rem 0 .75rem;}
h3{font-size:1.15rem;margin:1.4rem 0 .5rem;}
p{margin:0 0 1rem;max-width:72ch;}
ul,ol{margin:0 0 1.25rem;padding-left:1.4rem;}
li{margin:.35rem 0;}
img{max-width:100%;height:auto;}
.faq > .faq{border:0;padding:0;margin:0;}
@media(max-width:600px){p{max-width:none;}h1{font-size:1.75rem;}}
"""


def clean_url(file: str) -> str:
    return "/" if file == "index.html" else "/" + file[:-5]


def main():
    (CONTENT / "qa.css").write_text(QA_CSS, encoding="utf-8")

    # 404 page (Cloudflare serves this for missing paths).
    if not (CONTENT / "404.html").exists():
        (CONTENT / "404.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Page Not Found | Knox Demand</title>
<meta name="description" content="That page could not be found. Browse Knoxville home repair guides or search the library.">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{HOST}/404.html">
<link rel="stylesheet" href="qa.css">
<style>
body{{font-family:'Nunito',system-ui,sans-serif;line-height:1.65;color:#16202b;background:#fff;}}
main{{max-width:760px;margin:0 auto;padding:80px 20px 64px;}}
h1{{font-family:'Fredoka',sans-serif;font-size:2.4rem;line-height:1.15;margin:0 0 12px;}}
p{{color:#5b6770;max-width:60ch;}}
a{{color:#1f4e79;}}
.btn{{display:inline-block;background:#1f4e79;color:#fff;text-decoration:none;padding:12px 20px;border-radius:8px;font-weight:700;margin:18px 12px 0 0;}}
ul{{padding-left:22px;}}
</style>
</head>
<body>
<a class="skip-link" href="#main-content">Skip to content</a>
<main>
<p style="color:#5b6770;font-size:14px;letter-spacing:.08em;text-transform:uppercase;">Knox Demand</p>
<h1>Page not found</h1>
<p>The link may be old or the page may have moved. Try the search box or browse the full library of Knoxville home repair guides.</p>
<a class="btn" href="/">Go to the homepage</a>
<a class="btn" href="/browse">Browse all guides</a>
<p style="margin-top:28px;"><a href="/search">Search guides</a> &middot; <a href="/glossary">Home repair glossary</a></p>
</main>
</body>
</html>
""", encoding="utf-8")

    # Robots.txt.
    (CONTENT / "robots.txt").write_text(
        f"""User-agent: *
Allow: /
Disallow: /search-index.json
Disallow: /templates/
Disallow: /_redirects
Disallow: /qa.css.bak

Sitemap: {HOST}/sitemap.xml
""",
        encoding="utf-8",
    )

    # Cloudflare Pages caching headers.
    (CONTENT / "_headers").write_text("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: geolocation=(), microphone=(), camera=()

/*.html
  Cache-Control: public, max-age=0, must-revalidate

/*.css
  Cache-Control: public, max-age=604800

/*.js
  Cache-Control: public, max-age=604800

/*.png
  Cache-Control: public, max-age=31536000, immutable

/*.jpg
  Cache-Control: public, max-age=31536000, immutable

/*.jpeg
  Cache-Control: public, max-age=31536000, immutable

/*.webp
  Cache-Control: public, max-age=31536000, immutable

/*.svg
  Cache-Control: public, max-age=604800
""", encoding="utf-8")

    # Sitemap from the live file set, clean URLs.
    files = sorted(p.name for p in CONTENT.glob("*.html") if p.name != "404.html")
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="https://www.sitemaps.org/schemas/sitemap/0.9">']
    for f in files:
        loc = HOST + clean_url(f)
        if f == "index.html":
            priority, changefreq = "1.0", "weekly"
        elif f in {"browse.html", "glossary.html", "search.html", "about.html", "contact.html"}:
            priority, changefreq = "0.9", "weekly"
        else:
            priority, changefreq = "0.6", "monthly"
        lines.append("  <url>")
        lines.append(f"    <loc>{escape(loc, quote=True)}</loc>")
        lines.append(f"    <lastmod>{TODAY}</lastmod>")
        lines.append(f"    <changefreq>{changefreq}</changefreq>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (CONTENT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"qa.css, 404.html, robots.txt, _headers, sitemap.xml ({len(files)} URLs)")


if __name__ == "__main__":
    main()