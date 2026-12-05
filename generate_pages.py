# Main generator: apply original content + real image + page03 look to all stub pages from page 30.
import os, re, glob, json, html as _html
from content_detail import TOPIC_DETAIL
try:
    from hvac_content import HVAC_TOPICS
    TOPIC_DETAIL.update(HVAC_TOPICS)
except Exception:
    pass

BASE = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(BASE, "content")
IMG2 = os.path.join(CONTENT_DIR, "img2")
CACHE = os.path.join(BASE, "img_cache.json")

IMG_MANIFEST = json.load(open(CACHE)) if os.path.exists(CACHE) else {}

def img_for(key):
    m = IMG_MANIFEST.get(key, {})
    fn = m.get("file")
    if fn and os.path.exists(os.path.join(IMG2, fn)):
        return fn
    for m2 in IMG_MANIFEST.values():
        if m2.get("ok"):
            return m2["file"]
    return None

def esc(s):
    return _html.escape(str(s), quote=True)

def page_title(name, ptype):
    n = name.title()
    if ptype == "repair":
        return f"How to Fix {n} in 30 Minutes (No Pro Needed)"
    if ptype == "tips":
        return f"{n.title()} Tips: 10 Things Homeowners Get Wrong"
    if ptype == "cost":
        return f"How Much Does {n} Repair Cost in 2026? (Real Ranges)"
    if ptype == "checklist":
        return f"{n.title()} Checklist: What to Inspect Before You Start"
    if ptype == "guide":
        return f"Complete Guide to {n.title()} for Homeowners"
    if ptype == "near-me":
        return f"Local {n.title()} Repair Services Near You (How to Choose)"
    if ptype == "services":
        return f"{n.title()} Services: What to Expect and How to Choose"
    return f"{n.title()} — Knox Demand Home Guide"

def meta_desc(name, ptype):
    n = name
    if ptype == "repair":
        return f"Step-by-step guide to {n} repair. Diagnose the problem, fix it safely, and know when to call a pro. Real steps, parts, and costs for homeowners."
    if ptype == "tips":
        return f"{n} tips that actually help. Avoid common mistakes, spot problems early, and save money with practical homeowner advice."
    if ptype == "cost":
        return f"How much does {n} repair cost? Real price ranges, what drives the cost, and tips to avoid overpaying. Updated with typical 2026 pricing."
    if ptype == "checklist":
        return f"{n} checklist. Inspect these items before you start or hire someone. A practical, easy-to-follow checklist for homeowners."
    if ptype == "guide":
        return f"A complete, plain-English guide to {n}. Learn how it works, common problems, fixes, costs, and when to call a pro."
    if ptype == "near-me":
        return f"Looking for {n} services near you? Learn how to choose a reliable local pro, what to ask, and how to compare quotes."
    if ptype == "services":
        return f"{n.title()} services explained: what is included, how to choose a provider, and what to expect from a professional visit."
    return f"{n.title()} explained for homeowners: how it works, common problems, fixes, costs, and when to call a pro."

def generate_page(num, key, ptype, t):
    name = t.get("name", key.replace("-", " "))
    title = page_title(name, ptype)
    desc = meta_desc(name, ptype)
    img = img_for(key)
    img_alt = f"{name} {ptype} — Knox Demand home guide"
    intro = t.get("intro", "")
    causes = t.get("causes", [])
    steps = t.get("steps", [])
    cost = t.get("cost", "")
    tools = t.get("tools", [])
    quick = t.get("quick", "")
    faq = t.get("faq", [])

    if isinstance(tools, str):
        tools = [tools]

    faq_schema = ""
    if faq:
        ents = []
        for q, a in faq[:5]:
            ents.append(f'{{"@type":"Question","name":"{esc(q)}","acceptedAnswer":{{"@type":"Answer","text":"{esc(a)}"}}}}')
        faq_schema = ('<script type="application/ld+json">\n{\n  "@context":"https://schema.org",\n'
                     '  "@type":"FAQPage",\n  "mainEntity":[' + ", ".join(ents) + ']\n}\n</script>')

    causes_html = "".join(f"<li>{esc(x)}</li>" for x in causes[:5])
    steps_html = "".join(f"<li>{esc(x)}</li>" for x in steps[:8])
    tools_html = "".join(f"<li>{esc(x)}</li>" for x in tools[:6])
    faq_html = "".join(f'<div class="faq-q">{esc(q)}</div><div class="faq-a">{esc(a)}</div>' for q, a in faq[:5])

    img_block = ""
    if img:
        img_block = f'<img src="{img}" alt="{esc(img_alt)}" width="900" />'

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="article">
{"<meta name=\"image\" content=\"" + img + "\" />" if img else ""}
{"<meta property=\"og:image\" content=\"" + img + "\" />" if img else ""}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  :root{{--bg:#ffffff;--fg:#111111;--muted:#555555;--accent:#1f4e79;--border:#e0e0e0;--bg-light:#f4f4f5;}}
  *{{box-sizing:border-box;margin:0;padding:0;}}
  body{{font-family:'Nunito','Fredoka',system-ui,sans-serif;line-height:1.65;color:var(--fg);background:var(--bg);}}
  a{{color:var(--accent);}}
  .site-header{{color:#fff;background:var(--accent);position:sticky;top:0;z-index:100;box-shadow:0 2px 12px rgba(0,0,0,.12);}}
  .site-header .inner{{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;max-width:1100px;margin:0 auto;}}
  .site-header .brand{{font-size:19px;font-weight:700;color:#fff;text-decoration:none;}}
  .site-header .brand span{{font-weight:400;opacity:.9;}}
  main{{max-width:820px;margin:0 auto;padding:32px 20px 60px;}}
  h1{{font-size:28px;line-height:1.25;margin-bottom:12px;}}
  .meta{{color:var(--muted);font-size:13px;font-style:italic;margin-bottom:18px;}}
  .answer{{font-size:17px;line-height:1.7;margin-bottom:16px;}}
  .answer p{{margin-bottom:12px;}}
  .steps{{list-style:none;counter-reset:step;margin:12px 0 18px;}}
  .steps li{{counter-increment:step;margin-bottom:12px;padding-left:34px;position:relative;}}
  .steps li::before{{content:counter(step);position:absolute;left:0;top:0;width:22px;height:22px;background:var(--accent);color:#fff;border-radius:50%;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;}}
  ul.plain{{list-style:disc;padding-left:22px;margin-bottom:12px;}}
  ul.plain li{{margin-bottom:6px;}}
  .hero{{background:#f8f9fa;border:1px solid var(--border);border-radius:10px;padding:16px;margin:18px 0;text-align:center;}}
  .hero img{{max-width:100%;height:auto;border-radius:8px;}}
  .cta{{background:var(--bg-light);border:1px solid var(--border);border-radius:10px;padding:18px;margin:20px 0;}}
  .cta h3{{font-size:16px;margin-bottom:8px;}}
  .cta p{{font-size:14px;color:var(--muted);margin-bottom:10px;}}
  .cta a{{display:inline-block;background:var(--accent);color:#fff;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:600;font-size:14px;}}
  .faq-q{{font-weight:600;color:var(--accent);font-size:15px;margin-bottom:6px;}}
  .faq-a{{font-size:15px;margin-bottom:10px;}}
  .site-nav{{margin:24px 0;padding-top:18px;border-top:1px solid var(--border);display:flex;gap:16px;flex-wrap:wrap;}}
  .site-nav a{{color:var(--muted);text-decoration:none;font-size:14px;}}
  .site-nav a:hover{{color:var(--accent);}}
  footer{{max-width:820px;margin:40px auto 0;border-top:1px solid var(--border);padding:16px 20px 40px;font-size:13px;color:var(--muted);}}
</style>
{faq_schema}
</head>
<body>
<header class="site-header"><div class="inner"><a class="brand" href="index.html">Knox <span>Demand</span></a></div></header>
<main>
<h1>{esc(title)}</h1>
<p class="meta">Written for real homeowners, not AI.</p>
<div class="hero">{img_block}</div>
<div class="answer"><p>{esc(intro)}</p></div>
<h2>What Causes It</h2>
<ul class="plain">{causes_html}</ul>
<h2>What You'll Need</h2>
<ul class="plain">{tools_html}</ul>
<h2>Step-by-Step</h2>
<ol class="steps">{steps_html}</ol>
<div class="cta"><h3>Quick Fix</h3><p>{esc(quick)}</p></div>
<h2>What It Costs</h2>
<p>{esc(cost)}</p>
<h2>Common Questions</h2>
{faq_html}
<div class="cta"><h3>Ready to Fix It?</h3><p>Start with the steps above, and call a licensed professional for gas, electrical, structural, or major plumbing work.</p><a href="index.html">Browse All Home Repairs</a></div>
<nav class="site-nav"><a href="index.html">Home</a><a href="index.html">Fixes by Topic</a></nav>
</main>
<footer>Knox Demand — practical home repair guides for Knoxville homeowners.</footer>
</body>
</html>'''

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
    topic = topic.rstrip('-')
    return num, topic, typ, base

def base_topic(topic):
    words = topic.split('-')
    if len(words) >= 2 and words[0] == words[1]:
        return '-'.join(words[1:])
    if len(words) >= 2 and words[0] == words[-1]:
        return '-'.join(words[:-1])
    return topic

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

def map_topic(bt):
    # direct
    if bt in TOPIC_DETAIL:
        return bt
    cleaned = clean_topic(bt)
    if cleaned in TOPIC_DETAIL:
        return cleaned
    # alias map for messy variants
    alias = {
        'appliances-appliance-repair': 'appliance', 'appliance-repair': 'appliance',
        'appliances-appliance': 'appliance', 'appliance': 'appliance',
        'appliances-appliance-home': 'appliance', 'appliances-appliance-repairs': 'appliance',
        'dry-cleaning-dry-cleaning': 'dry-cleaning', 'dry-cleanings': 'dry-cleaning',
        'dry-cleaning-dry-cleaning-home': 'dry-cleaning', 'dry-cleaning-dry-cleanings': 'dry-cleaning',
        'pest_control-pest_control': 'pest_control', 'pest-control': 'pest_control',
        'pest_control-repair': 'pest_control', 'pest_control-pest_control-home': 'pest_control',
        'pest_control-pest_control-repair': 'pest_control',
        'plumbing-repair-plumbing': 'plumbing-repair', 'plumbing-repair': 'plumbing-repair',
        'plumbing-repair-plumbing-home': 'plumbing-repair', 'plumbing-repair-plumbing-repairs': 'plumbing-repair',
        'home-repair-home-repair': 'home-repair', 'home-repair': 'home-repair',
        'home-repair-home': 'home-repair', 'home-repair-home-repairs': 'home-repair',
        'local-home-repairs-local-home-repair': 'local-home-repairs',
        'local-home-repairs-local-home-repairs': 'local-home-repairs',
        'local-home-repairs-local-home': 'local-home-repairs',
        'local-home-repairs-local-home-home': 'local-home-repairs',
        'repair-service-repair-service': 'repair-service',
        'repair-service-repair-home-service': 'repair-service',
        'repair-service-repair-service-providers': 'repair-service',
        'services-service': 'services', 'services': 'services',
        'maintenance': 'maintenance', 'maintenance-maintenance': 'maintenance',
        'home-improvement-home-improvement': 'home-improvement', 'home-improvement-home-improvements': 'home-improvement',
        'handyman-handyman': 'handyman', 'handyman-services': 'handyman',
        'handyman-handymen': 'handyman', 'handyman-services-handymen': 'handyman',
        'contractor-contractors': 'contractor', 'contractors-contractor': 'contractor',
        'contractor': 'contractor', 'contractors': 'contractor',
        'DIY-diy': 'DIY', 'DIY-diys': 'DIY',
        'pest_control': 'pest_control', 'pest-control': 'pest_control',
    }
    if cleaned in alias:
        return alias[cleaned]
    # fuzzy: normalized containment
    btn = cleaned.replace("-", "")
    for k in TOPIC_DETAIL:
        kn = k.replace("-", "")
        if btn == kn or btn in kn or kn in btn:
            return k
    return None

def text_len(fp):
    try:
        with open(fp, encoding='utf-8') as f:
            c = f.read()
        text = re.sub(r'<script[^>]*>.*?</script>', '', c, flags=re.DOTALL|re.IGNORECASE)
        text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL|re.IGNORECASE)
        text = re.sub(r'<[^>]+>', ' ', text)
        return len(' '.join(text.split()))
    except Exception:
        return 0

def main(start=30, limit=None):
    pages = []
    for fp in glob.glob(os.path.join(CONTENT_DIR, "page*.html")):
        m = re.search(r'page(\d+)', os.path.basename(fp))
        if m:
            pages.append((int(m.group(1)), fp))
    pages.sort()
    rewritten = 0
    skipped = 0
    errors = []
    for num, fp in pages:
        if num < start: continue
        if limit and rewritten >= limit: break
        p = parse_page(fp)
        if not p: continue
        _, topic, typ, base = p
        if text_len(fp) >= 1200:
            skipped += 1
            continue
        bt = base_topic(topic)
        key = map_topic(bt)
        if key is None or key not in TOPIC_DETAIL:
            errors.append((num, base, f"no content for topic {bt}"))
            continue
        try:
            out = generate_page(num, key, typ, TOPIC_DETAIL[key])
            with open(fp, 'w', encoding='utf-8') as f:
                f.write(out)
            rewritten += 1
            print(f"rewrote p{num:3d}: {base[:42]:44s} -> {key}/{typ}")
        except Exception as e:
            errors.append((num, base, str(e)))
    print(f"\nDone. Rewritten: {rewritten}, Skipped (good): {skipped}, Errors: {len(errors)}")
    for e in errors[:30]:
        print("  ERR:", e)

if __name__ == "__main__":
    import sys
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
    main(start=start, limit=limit)
