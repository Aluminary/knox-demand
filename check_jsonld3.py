import re
import json
import urllib.request

# Check a broader set of pages for JSON-LD issues
pages_to_check = [
    'https://5cd66aa1.knox-demand.pages.dev/page01-afford.html',
    'https://5cd66aa1.knox-demand.pages.dev/page03-leaky-faucet.html',
    'https://5cd66aa1.knox-demand.pages.dev/page04-hvac-filter.html',
    'https://5cd66aa1.knox-demand.pages.dev/page05-unclog-sink.html',
    'https://5cd66aa1.knox-demand.pages.dev/page06-electrical.html',
    'https://5cd66aa1.knox-demand.pages.dev/page08-electrical.html',
    'https://5cd66aa1.knox-demand.pages.dev/page09-hvac-system.html',
    'https://5cd66aa1.knox-demand.pages.dev/page10-roof-gut.html',
    'https://5cd66aa1.knox-demand.pages.dev/page11-lawn.html',
    'https://5cd66aa1.knox-demand.pages.dev/page12-pests.html',
    'https://5cd66aa1.knox-demand.pages.dev/page13-safety.html',
    'https://5cd66aa1.knox-demand.pages.dev/page14-paint.html',
    'https://5cd66aa1.knox-demand.pages.dev/page15-checklist.html',
    'https://5cd66aa1.knox-demand.pages.dev/page16-pipe.html',
    'https://5cd66aa1.knox-demand.pages.dev/page17-bathroom-sink.html',
    'https://5cd66aa1.knox-demand.pages.dev/page07-toilet.html',
    'https://5cd66aa1.knox-demand.pages.dev/index.html',
]

for url in pages_to_check:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode('utf-8')
        
        ld_blocks = re.findall(r'<script[^>]+type=["\'][^"\']*application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S)
        issues = []
        
        for i, block in enumerate(ld_blocks):
            block_clean = block.replace('\r\n', '\n').replace('\r', '\n').strip()
            try:
                ld = json.loads(block_clean)
                if '@id' in ld and 'https://https://' in ld['@id']:
                    issues.append(f"Block {i}: @id has double https://")
                if 'url' in ld and 'https://https://' in ld['url']:
                    issues.append(f"Block {i}: url has double https://")
                if '@type' in ld and 'https://5cd66aa1.knox-demand.pages.dev' not in ld['@id'] and ld['@type'] == 'Organization':
                    issues.append(f"Block {i}: Organization uses wrong domain")
                if ld['@type'] == 'Article':
                    if 'https://https://' in ld.get('mainEntityOfPage', {}).get('@id', ''):
                        issues.append(f"Block {i}: Article mainEntityOfPage has double https://")
            except json.JSONDecodeError as e:
                issues.append(f"Block {i}: INVALID JSON - {e}")
        
        if issues:
            print(f"PROBLEMS on {url}:")
            for issue in issues:
                print(f"  - {issue}")
        else:
            print(f"OK on {url}")
    except Exception as e:
        print(f"ERROR on {url}: {e}")
