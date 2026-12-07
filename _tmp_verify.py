import csv, json, re, subprocess

# count broken meta pattern across a sample of pages by fetching all 700? use CSV for metas, raw for confirmation
rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
no_meta = [r["path"] for r in rows if not r["meta"]]
print("pages with no usable meta description:", len(no_meta))
print(no_meta)

# title diffs
si = json.loads(subprocess.run(["curl", "-sS", "https://5cd66aa1.knox-demand.pages.dev/search-index.json"], capture_output=True, text=True).stdout)["pages"]
simap = {p["slug"]: p for p in si}
print("\nSI entries:", len(si), "unique slugs:", len(simap))
print("empty titles:", sum(1 for p in si if not p.get("title")))
print("empty descriptions:", sum(1 for p in si if not p.get("description")))
print("duplicate titles:", len(si) - len({p.get("title") for p in si}))
print("duplicate slugs:", len(si) - len({p["slug"] for p in si}))

print("\ntitle diffs vs SI:")
for r in rows:
    if "differs from search-index" in r["status"]:
        slug = r["slug"]
        print(r["path"], "| live:", r["title"], "| SI:", simap.get(slug, {}).get("title"))

print("\nnot in SI:", sorted({r["path"] for r in rows if "not in search-index" in r["status"]}))

# broken meta prefix pattern check on the 15 pages + one control
print("\nbroken '<meta ' prefix check:")
for p in ["/page01-afford", "/page04-hvac-filter", "/page12-pests", "/page18-winterize"]:
    fn = "_tmp_check/chk" + re.sub(r"\W+", "_", p) + ".html"
    subprocess.run(["curl", "-sS", "https://5cd66aa1.knox-demand.pages.dev" + p, "-o", fn], check=True)
    raw = open(fn, encoding="utf-8", errors="replace").read()
    broken = len(re.findall(r">\s*name=[\"']description[\"']", raw, re.I))
    valid = len(re.findall(r"<meta\s+name=[\"']description[\"']", raw, re.I))
    print(f"{p:<24} broken={broken} valid={valid}")