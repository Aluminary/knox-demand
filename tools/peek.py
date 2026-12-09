import re, html, sys, os

path = sys.argv[1]
h = open(path, encoding="utf-8").read()
body = re.search(r'<div class="answer">(.*?)</div>', h, re.S)
if body:
    print("ANSWER:", " ".join(html.unescape(re.sub("<[^>]+>", " ", body.group(1))).split())[:400])
print("---sections---")
for m in re.finditer(r"<h2>(.*?)</h2>(.*?)(?=<h2>|<div class=\"related\"|<div class=\"cta\")", h, re.S):
    txt = " ".join(html.unescape(re.sub("<[^>]+>", " ", m.group(2))).split())
    print("\n##", m.group(1), "\n", txt[:500])
print("rows:", h.count("<tr>"), "faqs:", h.count('class="faq"'), "related_anchors:", len(re.findall(r'class="guide-card"', h)))