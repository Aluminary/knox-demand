import requests, re
from bs4 import BeautifulSoup
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
HOLS={"about.html","browse.html","glossary.html","privacy.html","search.html","page08-electrical.html","page500-story-home-journey.html","page501-story-home-fixes-planting.html"}

for host in ["https://5cd66aa1.knox-demand.pages.dev","https://e70725fe.knox-demand.pages.dev"]:
    print("="*100)
    print(host)
    for f in ["about.html","browse.html","glossary.html","privacy.html","page08-electrical.html","page500-story-home-journey.html","page501-story-home-fixes-planting.html","page01-afford.html","page19-bed-bug-bites.html","search.html"]:
        try:
            r=requests.get(host+"/"+f, timeout=30, headers=UA)
            soup=BeautifulSoup(r.text,"html.parser")
            title=soup.title.get_text().strip() if soup.title else ""
            h1=[re.sub(r"\s+"," ",h.get_text(" ",strip=True)) for h in soup.find_all("h1")]
            meta=len(re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', r.text, re.I))
            bad=r.text.count("https://https://")
            print(f"{f:44} {r.status_code} len={len(r.text):5} meta={meta} h1={len(h1)} badhost={bad} title={title[:60]!r}")
        except Exception as e:
            print(f"{f:44} ERR {e}")
