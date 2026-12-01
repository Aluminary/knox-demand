import re
import json
import urllib.request

# Check a few content pages for JSON-LD
pages_to_check = [
    'https://5cd66aa1.knox-demand.pages.dev/page07-toilet.html',
    'https://5cd66aa1.knox-demand.pages.dev/page01-afford.html',
    'https://5cd66aa1.knox-demand.pages.dev/page02-preapproval.html',
    'https://5cd66aa1.knox-demand.pages.dev/index.html',
]

for url in pages_to_check:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode('utf-8')
        
        # Find JSON-LD blocks
        ld_blocks = re.findall(r'<script[^>]+type=["\'][^"\']*application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S)
        print(f"\n=== {url} ===")
        print(f"JSON-LD blocks: {len(ld_blocks)}")
        
        for i, block in enumerate(ld_blocks):
            block_clean = block.replace('\r\n', '\n').replace('\r', '\n').strip()
            try:
                ld = json.loads(block_clean)
                print(f"  Block {i}: valid JSON, type={ld.get('@type')}")
                if '@id' in ld:
                    print(f"    @id: {ld['@id']}")
                if 'url' in ld:
                    print(f"    url: {ld['url'][:100]}")
            except json.JSONDecodeError as e:
                print(f"  Block {i}: INVALID JSON - {e}")
                print(f"    Content (first 300): {block_clean[:300]}")
    except Exception as e:
        print(f"\n=== {url} === ERROR: {e}")
