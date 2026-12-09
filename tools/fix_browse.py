import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
os.chdir('content')

# 1) dedupe guide-card links in browse.html (keep first occurrence of each href)
p = 'browse.html'
t = open(p, encoding='utf-8').read()
cards = re.findall(r'<a class="guide-card" href="([^"]+)"', t)
print("browse cards:", len(cards), "unique:", len(set(cards)))
seen = set()
keep = []
for i, h in enumerate(cards):
    if h in seen:
        continue
    seen.add(h)
    keep.append(i)
print("dupes removed:", len(cards) - len(keep))

# rebuild by removing the duplicate <a class="guide-card" ...>...</a> blocks in order
out = []
pos = 0
idx = 0
for m in re.finditer(r'<a class="guide-card" href="([^"]+)">.*?</a>', t, re.S):
    if idx in keep:
        out.append(t[pos:m.end()])
    else:
        print("  drop dup:", m.group(1))
    pos = m.end()
    idx += 1
out.append(t[pos:])
open(p, 'w', encoding='utf-8').write(''.join(out))
print("browse rewritten")

# 2) remove the duplicate page84 related entry on page82
p2 = 'page82_doors-doors-repair.html'
t2 = open(p2, encoding='utf-8').read()
links = re.findall(r'<li><a href="(page84_doors-doors-repair-near-me\.html)">', t2)
print("page84 links on page82:", len(links))
if len(links) > 1:
    # drop the second occurrence
    first = t2.find('<li><a href="page84_doors-doors-repair-near-me.html">')
    second = t2.find('<li><a href="page84_doors-doors-repair-near-me.html">', first + 1)
    if second != -1:
        end = t2.find('</li>', second) + len('</li>')
        t2 = t2[:second] + t2[end:]
        open(p2, 'w', encoding='utf-8').write(t2)
        print("page82 duplicate removed")