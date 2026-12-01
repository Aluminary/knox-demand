import re
import urllib.request

url = 'https://5cd66aa1.knox-demand.pages.dev/'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=30) as r:
    html = r.read().decode('utf-8')

# Find all JSON-LD blocks
ld_blocks = re.findall(r'<script[^>]+type=["\'][^"\']*application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S)
print("Number of JSON-LD blocks:", len(ld_blocks))
for i, block in enumerate(ld_blocks):
    print(f"\n=== Block {i} ===")
    print(block[:1000])

# Check for problematic URLs
bad_urls = re.findall(r'https?://https?://[^\"\\s<>]+\\.(?:png|jpg|jpeg|svg)', html, re.I)
print("\n\nBad URLs found:", bad_urls)

# Check for "https://https://" pattern
bad = re.findall(r'https://https://[^\"\\s<>]+', html)
print("Double https:// URLs:", bad)
