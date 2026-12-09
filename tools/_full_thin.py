import json, re, html, os

try:
    d = json.load(open("qa_report.json", encoding="utf-8"))
    print(type(d))
    if isinstance(d, dict):
        print(list(d.keys())[:20])
except Exception as e:
    print("qa_report err", e)

def full_words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(re.sub(r"\s+", " ", txt)).strip()
    return len(txt.split())

thin = []
for f in sorted(os.listdir("content")):
    if f.startswith("page") and f.endswith(".html"):
        w = full_words("content/" + f)
        if w < 550:
            thin.append((w, f))
print("full-text thin:", len(thin), "of 495")
for w, f in sorted(thin)[:25]:
    print(w, f)