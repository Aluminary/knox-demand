import json, os
si = json.load(open('search-index.json', encoding='utf-8'))['pages']
slugs = [p['slug'] for p in si]
print('entries:', len(slugs))
print('first 20:', slugs[:20])
print('last 20:', slugs[-20:])
import re
digits = [s for s in slugs if re.fullmatch(r'page\d+\.html', s)]
print('numeric page slugs:', len(digits))
print('numeric min/max:', (min(digits), max(digits)) if digits else None)
extras = [s for s in slugs if not re.fullmatch(r'page\d+\.html', s)]
print('non-numeric:', len(extras))
print('non-numeric sample:', extras[:40])
print('missing on disk:', [s for s in slugs if not os.path.exists(s)][:20])
print('disk page*.html count:', len([f for f in os.listdir('.') if re.fullmatch(r'page\d+.*\.html', f)]))