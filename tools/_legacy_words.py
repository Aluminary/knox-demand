import re, os
for f in ['page01-afford.html','page04-hvac-filter.html','page09-hvac-system.html','page12-pests.html','page13-safety.html','page17-bathroom-sink.html','page284_phone-phone-repair.html']:
    h = open('content/' + f, encoding='utf-8', errors='ignore').read()
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S | re.I)
    body = re.sub(r'<[^>]+>', ' ', body)
    w = len(re.findall(r"[A-Za-z0-9']+", body))
    print(f, w, 'h2:', len(re.findall(r'<h2', h, flags=re.I)), 'img:', len(re.findall(r'<img', h, flags=re.I)), 'table:', len(re.findall(r'<table', h, flags=re.I)), 'faq:', h.lower().count('faq'))
    print('   title:', re.search(r'<title>(.*?)</title>', h, re.S|re.I).group(1)[:100])