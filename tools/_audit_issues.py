import json

rows = json.load(open("tools/site_audit.json", encoding="utf-8"))
print("pages", len(rows))

def show(r, keys):
    print(r["file"], {k: r[k] for k in keys if r.get(k)})

print("\n-- title outside 50-60")
for r in rows:
    if not (50 <= r["title_len"] <= 60):
        print(r["title_len"], r["file"], "|", r["title"])

print("\n-- desc <150")
for r in rows:
    if r["desc_len"] < 150:
        print(r["desc_len"], r["file"], "|", r["desc"][:200])

print("\n-- missing canonical / og")
for r in rows:
    if r["canonical_missing"] or r["og_url_missing"]:
        print(r["file"], "canon", r["canonical"], "og", r["og_url_missing"])

print("\n-- broken links")
for r in rows:
    if r["broken_links"]:
        print(r["file"], r["broken_link_list"])

print("\n-- no CTA")
for r in rows:
    if not r["cta"]:
        print(r["file"], r["words"])

print("\n-- no FAQ")
for r in rows:
    if not r["faq"]:
        print(r["file"], r["words"])

print("\n-- no related")
for r in rows:
    if not r["related"]:
        print(r["file"], r["words"])

print("\n-- orphan")
for r in rows:
    print(r["file"], r["words"])