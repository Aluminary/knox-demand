import os
import re
from bs4 import BeautifulSoup

canon = 0
noindex = 0
ld = 0
total = 0
for f in sorted(os.listdir("content")):
    if not f.endswith(".html"):
        continue
    total += 1
    html = open("content/" + f, encoding="utf-8", errors="ignore").read()
    soup = BeautifulSoup(html, "html.parser")
    if soup.find("link", attrs={"rel": re.compile("^canonical$", re.I)}):
        canon += 1
    if soup.find("link", attrs={"rel": re.compile("^canonical$", re.I)}) is None:
        pass
    robots = soup.find("meta", attrs={"name": re.compile("^robots$", re.I)})
    rc = (robots.get("content") or "").lower() if robots else ""
    if "noindex" in rc:
        noindex += 1
    if soup.find("script", attrs={"type": re.compile(r"ld\+json", re.I)}):
        ld += 1

print("total", total)
print("canonical", canon)
print("meta noindex", noindex)
print("has jsonld", ld)