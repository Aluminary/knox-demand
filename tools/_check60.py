import re

t = open("content/page60_hvac-security-system.html", encoding="utf-8").read()
for m in re.finditer(r"<meta[^>]*>", t, re.I):
    s = m.group(0)
    if "description" in s.lower() or "og:" in s.lower():
        print(s[:300])
        print("---")