import json, os, re, urllib.request

os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))

print("pages with !=1 ld block:", [(x["slug"], x["ld_blocks"], x["ld_valid"]) for x in r if x["ld_blocks"] != 1])
print("pages with 0 ld:", [x["slug"] for x in r if x["ld_blocks"] == 0])
print("ld invalid:", [(x["slug"], x["ld_blocks"], x["ld_valid"]) for x in r if x["ld_valid"] != x["ld_blocks"]])

for slug in ["page13-safety.html", "page01-afford.html", "index.html"]:
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "identity"})
    html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    print(f"\n=== {slug}: {len(blocks)} LD blocks ===")
    for i, b in enumerate(blocks):
        print(f"--- block {i} (len {len(b)}) ---")
        print(b[:900])
    for pat in ['<meta name="description"', 'rel="canonical"', 'og:url', 'og:description']:
        print(pat, "->", len(re.findall(re.escape(pat), html, re.I)))