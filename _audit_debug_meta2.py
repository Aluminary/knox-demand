import requests, re
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
r=requests.get("https://5cd66aa1.knox-demand.pages.dev/page01-afford.html",timeout=30,headers=UA)
t=r.text
print("status", r.status_code, "len", len(t), "url", r.url)
print("occurrences 'description':", len(re.findall("description", t, re.I)))
for m in re.finditer(r"<meta[^>]*>", t, re.I):
    print("META:", m.group(0)[:300])
print("--- head 2000 ---")
print(t[:2500])
