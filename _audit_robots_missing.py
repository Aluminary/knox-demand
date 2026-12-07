import os, re
from bs4 import BeautifulSoup
for f in ["about.html","browse.html","glossary.html","privacy.html","search.html","page08-electrical.html","page500-story-home-journey.html","page501-story-home-fixes-planting.html"]:
    p=os.path.join("content",f)
    t=open(p,encoding="utf-8",errors="replace").read()
    soup=BeautifulSoup(t,"html.parser")
    robots=""
    for m in soup.find_all("meta", attrs={"name":re.compile("robots",re.I)}):
        robots=m.get("content","")
    print(f"{f:45} robots={robots!r} len={len(t)}")
