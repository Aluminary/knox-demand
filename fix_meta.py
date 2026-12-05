# Post-process: fix meta descriptions to 150-160 chars, clean duplicated words in titles.
import os, re, glob

BASE = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(BASE, "content")

def parse_page(fp):
    base = os.path.basename(fp)
    m = re.match(r'page(\d+)_(.+)\.html(\.html)?$', base)
    if not m: return None
    num = int(m.group(1))
    slug = m.group(2)
    if slug.endswith('near-me'): typ = 'near-me'
    elif slug.endswith('-cost'): typ = 'cost'
    elif slug.endswith('-tips'): typ = 'tips'
    elif slug.endswith('-checklist'): typ = 'checklist'
    elif slug.endswith('-guide'): typ = 'guide'
    elif slug.endswith('-services'): typ = 'services'
    elif slug.endswith('-repairs') or slug.endswith('-repair'): typ = 'repair'
    elif slug.endswith('-home-repair') or slug.endswith('-home-repairs') or slug.endswith('-home'): typ = 'home'
    else: typ = 'page'
    topic = slug
    for t in ['near-me','-cost','-tips','-checklist','-guide','-services','-repairs','-repair','-home-repair','-home-repairs','-home']:
        if topic.endswith(t): topic = topic[:-len(t)]; break
    return num, topic, typ, base

def clean_topic(topic):
    for t in ['near-me','-cost','-tips','-checklist','-guide','-services','-repairs','-repair','-home-repair','-home-repairs','-home']:
        if topic.endswith(t): topic = topic[:-len(t)]; break
    words = topic.split('-')
    changed = True
    while changed and len(words) >= 2:
        changed = False
        if words[0] == words[1]:
            words = words[1:]; changed = True
        elif words[0] == words[-1]:
            words = words[:-1]; changed = True
    return '-'.join(words).rstrip('-')

def make_desc(topic, typ):
    n = clean_topic(topic).replace('-', ' ').strip() or "home repair"
    if typ == 'repair':
        base = f"How to fix {n} step by step. Diagnose the problem, do the repair safely, and know when to call a pro. Real tools, parts, and cost tips for homeowners in Knoxville and beyond."
    elif typ == 'tips':
        base = f"{n.title()} tips that actually help. Avoid the common mistakes homeowners make, spot problems early, and save money with practical, plain-English advice."
    elif typ == 'cost':
        base = f"How much does {n} repair cost in 2026? Real price ranges, what drives the total, and simple tips to avoid overpaying when you hire a pro or DIY."
    elif typ == 'checklist':
        base = f"{n.title()} checklist. Inspect these key items before you start the job or hire someone. A practical, easy-to-follow list for Knoxville homeowners."
    elif typ == 'guide':
        base = f"A complete, plain-English guide to {n}. Learn how it works, common problems, how to fix them, typical costs, and when to call a licensed professional."
    elif typ == 'near-me':
        base = f"Looking for {n} services near you? Learn how to choose a reliable local pro, what to ask, how to compare quotes, and what a fair price looks like."
    elif typ == 'services':
        base = f"{n.title()} services explained: what is included, how to choose a trustworthy provider, and exactly what to expect from a professional visit."
    else:
        base = f"{n.title()} explained for homeowners: how it works, common problems, how to fix them, typical costs, and when to call a pro."
    if len(base) < 150:
        base = base + " Practical guidance written for real homeowners, not AI."
    if len(base) > 158:
        base = base[:155].rsplit(' ', 1)[0] + '.'
    return base

def make_title(topic, typ):
    n = clean_topic(topic).replace('-', ' ').strip().title() or "Home Repair"
    if typ == 'repair':
        title = f"How to Fix {n} in 30 Minutes (No Pro Needed)"
    elif typ == 'tips':
        title = f"{n} Tips: 10 Things Homeowners Get Wrong"
    elif typ == 'cost':
        title = f"How Much Does {n} Repair Cost in 2026? (Real Ranges)"
    elif typ == 'checklist':
        title = f"{n} Checklist: What to Inspect Before You Start"
    elif typ == 'guide':
        title = f"Complete Guide to {n} for Homeowners"
    elif typ == 'near-me':
        title = f"Local {n} Repair Services Near You (How to Choose)"
    elif typ == 'services':
        title = f"{n} Services: What to Expect and How to Choose"
    else:
        title = f"{n} — Knox Demand Home Guide"
    if len(title) > 60:
        title = title[:57].rsplit(' ', 1)[0] + '...'
    return title

def fix_page(fp):
    with open(fp, encoding='utf-8') as f:
        c = f.read()
    p = parse_page(fp)
    if not p: return None
    num, topic, typ, base = p
    if num < 30: return None
    new_desc = make_desc(topic, typ)
    new_title = make_title(topic, typ)
    c2 = re.sub(r'(<title>)(.*?)(</title>)', lambda m: m.group(1) + new_title + m.group(3), c, count=1, flags=re.DOTALL)
    if re.search(r'<meta name="description" content="[^"]*"', c2):
        c2 = re.sub(r'(<meta name="description" content=")([^"]*)(")', lambda m: m.group(1) + new_desc + m.group(3), c2, count=1)
    else:
        c2 = re.sub(r'(<meta name="viewport"[^>]*>)', lambda m: m.group(1) + f'\n<meta name="description" content="{new_desc}">', c2, count=1)
    c2 = re.sub(r'(<meta property="og:title" content=")(.*?)(")', lambda m: m.group(1) + new_title + m.group(3), c2, count=1, flags=re.DOTALL)
    c2 = re.sub(r'(<meta property="og:description" content=")(.*?)(")', lambda m: m.group(1) + new_desc + m.group(3), c2, count=1, flags=re.DOTALL)
    c2 = re.sub(r'("headline":\s*")(.*?)(")', lambda m: m.group(1) + new_title + m.group(3), c2, count=1, flags=re.DOTALL)
    if c2 != c:
        with open(fp, 'w', encoding='utf-8') as f:
            f.write(c2)
        return True
    return False

changed = 0
for fp in sorted(glob.glob(os.path.join(CONTENT_DIR, "page*.html"))):
    if fix_page(fp):
        changed += 1
print(f"Pages fixed: {changed}")

short = 0
total = 0
for fp in sorted(glob.glob(os.path.join(CONTENT_DIR, "page*.html"))):
    m = re.match(r'page(\d+)', os.path.basename(fp))
    if not m or int(m.group(1)) < 30: continue
    with open(fp, encoding='utf-8') as f:
        c = f.read()
    d = re.search(r'name="description" content="(.*?)"', c)
    if d:
        total += 1
        if len(d.group(1)) < 145:
            short += 1
print(f"Meta desc check: {total} pages, {short} under 145 chars")
