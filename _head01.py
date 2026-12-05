import requests, re
BASE = "https://5cd66aa1.knox-demand.pages.dev"
r = requests.get(BASE + "/page01-afford.html", timeout=30)
t = r.text
print("len", len(t))
# print everything before <body>
head = t.split("<body>")[0] if "<body>" in t else t[:4000]
print(head[:4000])
print("\n--- meta tags ---")
for m in re.finditer(r"<meta[^>]*>", t, re.I):
    print(m.group(0)[:300])
