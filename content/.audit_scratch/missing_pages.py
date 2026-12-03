import urllib.request
ROOT = "https://5cd66aa1.knox-demand.pages.dev"
tests = [
    ('about.html','about'), ('glossary.html','glossary'), ('search.html','search'),
    ('page08-electrical.html','page08-electrical'), ('page500-story-home-journey.html','page500'),
    ('page501-story-home-fixes-planting.html','page501'),
]
for html,name in tests:
    for suffix in ['', '.html']:
        try:
            req = urllib.request.Request(ROOT+"/"+name+suffix, headers={"User-Agent":"Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as fh:
                print(f"{name}{suffix}: HTTP {fh.status} | title:", end=' ')
                body = fh.read().decode('utf-8','replace')
                import re
                t = re.search(r'<title>(.*?)</title>', body, re.I|re.S)
                print(t.group(1).strip()[:60] if t else '?')
                break
        except Exception as e:
            last = e
    else:
        print(f"{name}: all redirects failed")
