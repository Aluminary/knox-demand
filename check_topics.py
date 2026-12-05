import os, re, glob
from content_detail import TOPIC_DETAIL

TYPE_SUFFIXES = ['near-me','-cost','-tips','-checklist','-guide','-services','-repairs','-repair','-home-repair','-home-repairs','-home']

def clean_topic(slug):
    topic = slug
    changed = True
    while changed:
        changed = False
        for t in TYPE_SUFFIXES:
            if topic.endswith(t) and len(topic) > len(t)+2:
                topic = topic[:-len(t)].rstrip('-')
                changed = True
                break
    words = topic.split('-')
    if len(words) >= 2 and words[0] == words[1]:
        topic = '-'.join(words[1:])
    if len(words) >= 2 and words[0] == words[-1]:
        topic = '-'.join(words[:-1])
    return topic

def resolve(bt):
    if bt in TOPIC_DETAIL:
        return bt
    btn = bt.replace("-", "")
    for k in TOPIC_DETAIL:
        kn = k.replace("-", "")
        if btn == kn or btn in kn or kn in btn:
            return k
    return None

all_topics = set()
for fp in sorted(glob.glob("content/page*.html")):
    m = re.match(r'page(\d+)', os.path.basename(fp))
    if not m or int(m.group(1)) < 30:
        continue
    base = os.path.basename(fp)
    slug = re.sub(r'^page\d+_', '', base)
    slug = re.sub(r'\.html(\.html)?$', '', slug)
    all_topics.add(clean_topic(slug))

print(f"Distinct cleaned topics: {len(all_topics)}")
unresolved = set()
for t in sorted(all_topics):
    r = resolve(t)
    if r is None:
        unresolved.add(t)
print(f"\nUnresolved (need content): {len(unresolved)}")
for t in sorted(unresolved):
    print(f"  {t}")
