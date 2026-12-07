import requests, re
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
BASE="https://5cd66aa1.knox-demand.pages.dev"
for p in ["/page01-afford.html","/page100_appliances-appliance-repairs-near-me.html","/page19-bed-bug-bites.html","/search.html","/"]:
    r=requests.get(BASE+p,timeout=30,headers=UA)
    t=r.text
    cans=re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>',t,re.I)
    print("="*80)
    print(p, r.status_code, "canonicals:", len(cans))
    for c in cans[:3]:
        print("  ", c[:300])
    print("  doubled host in canonicals:", sum("https://https://" in c for c in cans))
