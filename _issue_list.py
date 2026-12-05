import json, os, re, subprocess, collections

res = json.load(open("_audit_seo2_full.json"))
si = {p["slug"] for p in json.load(open("/tmp/si.json"))["pages"]}

# internal links -> slugs not in search index
ext = collections.Counter()
linked_outside = collections.Counter()
for r in res:
    for href in r.get("links", []):
        if not href.startswith("http"):
            continue
        m = re.match(r"https://5cd66aa1\.knox-demand\.pages\.dev/(.+?)(?:\?.*)?$", href)
        if m:
            s = m.group(1)
            if s.endswith(".html"):
                s = s[:-5]
            if s not in si and s != "index.html":
                linked_outside[s] += 1
print("internal links to non-indexed slugs:", sum(linked_outside.values()), "distinct:", len(linked_outside))
print(linked_outside.most_common(15))

# pages with any issue
issues = collections.defaultdict(list)
for r in res:
    s = r["slug"]
    if r.get("broken_meta"):
        issues[s].append("meta-broken-tag")
    if not r.get("meta"):
        issues[s].append("no-meta")
    if r.get("doubled_domain"):
        issues[s].append("schema-doubled-domain")
    if "BreadcrumbList" not in (r.get("ld_types") or []):
        issues[s].append("no-breadcrumb")
    if "Organization" not in (r.get("ld_types") or []):
        issues[s].append("no-org")
    t = r.get("title") or ""
    if 0 < len(t) < 30:
        issues[s].append("title<30")
    if len(t) > 60:
        issues[s].append("title>60")
    m = r.get("meta") or ""
    if 0 < len(m) < 100:
        issues[s].append("meta<100")
    if r.get("h1_count") != 1:
        issues[s].append("h1count")

print("\npages with >=1 issue:", len(issues), "of", len(res))
print("issue count distribution:", collections.Counter(len(v) for v in issues.values()))
print("total issue flags:", sum(len(v) for v in issues.values()))

print("\npages with schema/meta issues (excl. breadcrumb/org):")
for s, v in sorted(issues.items()):
    core = [x for x in v if x not in ("no-breadcrumb", "no-org")]
    if core:
        print(" ", s, core)

print("\n=== git dates ===")
print(subprocess.run(["git", "log", "-5", "--format=%h %ad %s", "--date=short"], capture_output=True, text=True).stdout)
print("\n=== last commit changed files count ===")
print(subprocess.run(["git", "show", "--stat", "--oneline", "HEAD"], capture_output=True, text=True).stdout[:1500])