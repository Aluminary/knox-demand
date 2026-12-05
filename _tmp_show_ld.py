import re, json, sys
h = open('_tmp_live_p03.html', encoding='utf-8').read()
print('canonical:', re.findall(r'<link[^>]+canonical[^>]*>', h, re.I))
print('ogurl:', re.findall(r'<meta[^>]+og:url[^>]*>', h, re.I))
print('robots meta:', re.findall(r'<meta[^>]+robots[^>]*>', h, re.I))
for b in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I):
    print('JSONLD len:', len(b))
    print(b[:1200])