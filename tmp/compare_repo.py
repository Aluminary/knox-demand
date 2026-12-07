import csv
import json
import os
import re
import sys
from bs4 import BeautifulSoup

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def parse_local(path):
    if not os.path.exists(path):
        return None
    soup = BeautifulSoup(open(path, encoding="utf-8", errors="ignore").read(), "html.parser")
    t = clean(soup.title.get_text() if soup.title else "")
    m = ""
    for x in soup.find_all("meta", attrs={"name": re.compile("^description$", re.I)}):
        if x.get("content"):
            m = clean(x.get("content"))
            break
    h1s = [clean(h.get_text(" ", strip=True)) for h in soup.find_all("h1")]
    return {"title": t, "meta": m, "h1": h1s[0] if h1s else "", "h1_count": len(h1s)}

for csv_path, label in [
    ("tmp/audit_5cd_20261206_2020.csv", "5cd66aa1"),
    ("tmp/audit_apex_20261206_2020.csv", "apex"),
]:
    print("=" * 70)
    print(label)
    rows = list(csv.DictReader(open(csv_path, encoding="utf-8-sig")))
    same_title = same_meta = same_h1 = 0
    no_local = 0
    diffs = []
    for r in rows:
        slug = r.get("slug") or (r["path"].strip("/") + ".html")
        if r["path"] in ("/", "/index.html"):
            slug = "index.html"
        local = parse_local("content/" + slug)
        if not local:
            no_local += 1
            continue
        if r["title"] == local["title"]:
            same_title += 1
        else:
            diffs.append((r["path"], r["title"], local["title"]))
        if r["meta"] == local["meta"]:
            same_meta += 1
        if r["h1"] == local["h1"]:
            same_h1 += 1
    print(f"rows={len(rows)} local_missing={no_local}")
    print(f"title match={same_title} meta match={same_meta} h1 match={same_h1}")
    print(f"title diffs={len(diffs)}")
    for d in diffs[:8]:
        print("  ", d[0], "| live:", d[1][:80], "| local:", d[2][:80])