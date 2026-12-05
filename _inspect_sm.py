import re
s = open('/tmp/sitemap.xml', encoding='utf-8', errors='replace').read()
print(s[:3000])
print('---loc count---')
print(len(re.findall(r'<loc>', s)))