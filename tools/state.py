import os

root = 'content'
redir = set()
for line in open(os.path.join(root, '_redirects'), encoding='utf-8', errors='ignore'):
    line = line.strip()
    if line and not line.startswith('#'):
        redir.add(line.split()[0].lstrip('/'))

htmls = [f for f in sorted(os.listdir(root)) if f.endswith('.html')]
print('html total', len(htmls))
print('in redirects', len([f for f in htmls if f in redir]))
live = [f for f in htmls if f not in redir]
print('live', len(live))
print('page* live', len([f for f in live if f.startswith('page')]))

# count words for live page* pages
import re
def words(f):
    h = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<style.*?</style>', ' ', h, flags=re.S | re.I)
    return len(re.sub(r'<[^>]+>', ' ', h).split())

live_pages = [f for f in live if f.startswith('page')]
print('live page* under 550:', len([f for f in live_pages if words(f) < 550]))
print('live page* 550-700:', len([f for f in live_pages if 550 <= words(f) < 700]))
print('live page* 700+:', len([f for f in live_pages if words(f) >= 700]))