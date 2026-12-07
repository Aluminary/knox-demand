import re, subprocess, json

subprocess.run(["curl", "-sS", "https://5cd66aa1.knox-demand.pages.dev/page12-pests", "-o", "_tmp_check/p12.html"], check=True)
raw = open("_tmp_check/p12.html", encoding="utf-8", errors="replace").read()
print("len", len(raw))
for m in re.finditer(r"<meta[^>]*>", raw, re.I | re.S):
    tag = m.group(0)
    if "description" in tag.lower() or "viewport" in tag.lower():
        print("META TAG:", repr(tag[:400]))
print()
# head snippet
print(raw[:1800])