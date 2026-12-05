import re, os

f = "content/page01-afford.html"
html = open(f, encoding="utf-8", errors="replace").read()
print("bytes:", os.path.getsize(f))
print("\nall meta tags in <head>:")
for m in re.findall(r"<meta\b[^>]*>", html, re.I):
    print("  ", m[:220])
print("\nlink rel=canonical:", re.findall(r'<link[^>]*rel="canonical"[^>]*>', html, re.I)[:2])
print("og:title:", re.findall(r'<meta[^>]*property="og:title"[^>]*>', html, re.I)[:2])
print("\nhead sample (first 1200 chars after <head>):")
i = html.lower().find("<head")
print(html[i:i+1200])