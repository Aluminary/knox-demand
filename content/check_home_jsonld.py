import re
h = open("content/live_home.html", encoding="utf-8", errors="ignore").read()
lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
for i, l in enumerate(lds):
    if "Organization" in l or "url" in l or "logo" in l:
        print(f"--- block {i} ---")
        for line in l.splitlines():
            if "url" in line or "logo" in line or "@id" in line or "@type" in line:
                print(" ", line.strip()[:110])
