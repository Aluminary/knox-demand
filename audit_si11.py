import re
html = open('/tmp/page01.html').read()
# Try different regex patterns
patterns = [
    r'name=["\']description["\'\s][^>]*content=["\']([^"\']*)["\']',
    r'name=["\']description["\']\s+content=["\']([^"\']*)["\']',
    r'name=["\']description["\'].*?content=["\']([^"\']*)["\']',
    r'<meta\s+name=["\']description["\'].*?content=["\']([^"\']*)["\']',
]
for p in patterns:
    m = re.search(p, html, re.I)
    print(p, '->', m.group(1) if m else 'None')
