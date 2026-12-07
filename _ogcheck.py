import re, urllib.request, urllib.error, html, json, time

BASE='https://5cd66aa1.knox-demand.pages.dev'
UA={'User-Agent':'Mozilla/5.0'}
def get(slug):
    req=urllib.request.Request(BASE+'/'+slug, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode('utf-8','ignore')
    except Exception as e:
        return 0, ''

for s in ['page01-afford.html','page19-bed-bug-bites.html','page21-mattress.html','page102_home-repair-home-repair-checklist.html','about.html','search.html']:
    st,h=get(s)
    ogurl=re.search(r'<meta[^>]+property=["\']og:url["\'][^>]*>',h,re.I)
    can=re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>',h,re.I)
    ogi=re.search(r'<meta[^>]+property=["\']og:image["\'][^>]*>',h,re.I)
    print('\n',s,st)
    print(' og:url:', ogurl.group(0)[:300] if ogurl else 'NONE')
    print(' canonical:', can[0][:200] if can else 'NONE')
    print(' og:image:', ogi.group(0)[:200] if ogi else 'NONE')
