import re, json, os

s = open("content/sitemap.xml", encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc>", s)
print("sitemap urls:", len(locs))
for l in locs[:8]:
    print("  ", l)

print("\nqa_report keys:")
try:
    d = json.load(open("qa_report.json"))
    print(type(d), list(d)[:10] if isinstance(d, dict) else len(d))
except Exception as e:
    print("err", e)

print("\nfiles in content html:", len([f for f in os.listdir("content") if f.endswith(".html")]))