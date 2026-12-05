import re
h = open('_audit_work/p04.html', encoding='utf-8', errors='ignore').read()
print('len', len(h))
print('href count', h.count('href='))
print('html refs', len(re.findall(r'href="[^"]*\.html', h)))
print('clean refs', len(re.findall(r'href="/(?!https?://)[^"/]+"', h)))
print('sample hrefs:', re.findall(r'href="[^"]{0,90}"', h)[:15])
print('script tags:', h.count('<script'))
print('inline json:', h.count('application/ld+json'))
