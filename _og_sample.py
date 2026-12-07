import re, urllib.request, urllib.error, random, time

BASE='https://5cd66aa1.knox-demand.pages.dev'
UA={'User-Agent':'Mozilla/5.0'}
slugs=['page01-afford.html','page02-preapproval.html','page03-leaky-faucet.html','page04-hvac-filter.html','page05-unclog-sink.html','page06-electrical.html','page07-toilet.html','page09-hvac-system.html','page10-roof-gut.html','page11-lawn.html','page12-pests.html','page13-safety.html','page14-paint.html','page15-checklist.html','page16-pipe.html','page17-bathroom-sink.html','page18-winterize.html','page19-bed-bug-bites.html','page19-garden-bed.html','page20-toddler-bed.html','page21-mattress.html','page22-winter.html','page23-hvac-furnace-repair.html','page24-','page25-hvac-boiler-repair.html','page27-hvac-ac-repair.html','page28-','page29-hvac-hvac-maintenance.html','page30-','page31-hvac-heat-pump-repair.html']
slugs=[s for s in slugs if s and not s.endswith('-')]
valid=malformed=none=0
examples=[]
for s in slugs:
    try:
        req=urllib.request.Request(BASE+'/'+s, headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            h=r.read().decode('utf-8','ignore')
    except Exception:
        continue
    m=re.search(r'<meta[^>]+property=["\']og:url["\'][^>]*content=["\'](.*?)["\']', h, re.I|re.S)
    if not m:
        none+=1
    elif 'https://https://' in m.group(1) or m.group(1).count('knox-demand.pages.dev')!=1:
        malformed+=1
        if len(examples)<3: examples.append((s,m.group(1)[:160]))
    else:
        valid+=1
print('sample:', len(slugs), 'valid og:url:', valid, 'malformed:', malformed, 'none:', none)
for e in examples: print(e)
