import re, os

root = r"C:\Users\Nathans first comput\knox\content"
for f in ["page01-afford.html", "page100_appliances-appliance-repairs-near-me.html", "page99_repair-service-repair-services.html"]:
    p = os.path.join(root, f)
    if not os.path.exists(p):
        print(f, "MISSING in content/")
        continue
    html = open(p, encoding="utf-8", errors="ignore").read()
    canon = re.search(r'<link[^>]*canonical[^>]*>', html, re.I)
    meta = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I)
    print(f"--- {f} len={len(html)}")
    print("   canon:", (canon.group(0)[:150] if canon else None))
    print("   meta :", (meta.group(0)[:140] if meta else None))
