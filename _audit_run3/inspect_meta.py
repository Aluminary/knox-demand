import re, os
for f in ["_audit_run3/p1.html"]:
    html = open(f, encoding="utf-8", errors="ignore").read()
    print("FILE", f, "len", len(html))
    for tag in ["title", "meta description", "h1"]:
        m = re.search(r"<" + tag + r"[^>]*>", html, re.I | re.S)
        print(tag, "->", (m.group(0)[:300] if m else "NOT FOUND"))
    print("meta count", len(re.findall(r'<meta', html, re.I)))
    print("name=description count", len(re.findall(r'name=["\']description["\']', html, re.I)))
    print("content= description count", len(re.findall(r'content=["\'][^"\']*description', html, re.I)))
    print("canonical", re.findall(r'<link[^>]*canonical[^>]*>', html, re.I)[:3])
    # show head snippet
    print("HEAD:\n", html[:2500])