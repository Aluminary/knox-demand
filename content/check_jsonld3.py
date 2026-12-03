import re, sys
fn = sys.argv[1] if len(sys.argv) > 1 else "content/live_p01.html"
h = open(fn, encoding="utf-8", errors="ignore").read()
lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
print(f"=== {fn} === {len(lds)} JSON-LD blocks")
for i, l in enumerate(lds):
    if "url" in l or "logo" in l or "@id" in l or "mainEntityOfPage" in l or "@type" in l:
        print(f"--- block {i} ---")
        for line in l.splitlines():
            s = line.strip()
            if any(k in s for k in ["url", "logo", "@id", "mainEntityOfPage", "@type", "name", "author"]):
                print(" ", s[:110])
