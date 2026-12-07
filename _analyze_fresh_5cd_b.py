import json, os, re, hashlib

base = r"C:\Users\Nathans first comput\knox\content"
data = json.load(open(r"C:\Users\Nathans first comput\knox\_audit_fresh_5cd.json", encoding="utf-8"))
res = {r["slug"]: r for r in data["results"]}

def local_info(slug):
    p = os.path.join(base, slug)
    if not os.path.exists(p):
        return "MISSING"
    h = open(p, "rb").read()
    t = re.search(rb"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    d = re.search(rb'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S | re.I)
    h1 = re.findall(rb"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    return f"bytes={len(h)} title={re.sub(rb'\\s+',b' ',t.group(1)).decode('utf-8','replace')[:70] if t else 'NONE'} h1={len(h1)} desc={len(d.group(1)) if d else 0} sha={hashlib.sha256(h).hexdigest()[:12]}"

print("=== local vs live for homepage-fallbacks ===")
for s in ["index.html","about.html","browse.html","contact.html","glossary.html","page08-electrical.html",
          "page27_hvac-boiler-repair.html","page500-story-home-journey.html","page501-story-home-fixes-planting.html",
          "privacy.html","terms.html","search.html"]:
    r = res.get(s, {})
    print(f"{s:<48} live={r.get('http')} bytes={r.get('bytes')} hash={r.get('sha')}")
    print(f"    local: {local_info(s)}")

print("\n=== passing pages ===")
def status(r):
    reasons = []
    if r["http"] != 200: reasons.append("http")
    if r["slug"] != "index.html" and r.get("homepage_fallback"): reasons.append("fallback")
    if not r.get("title"): reasons.append("no title")
    elif r["title_len"] < 50: reasons.append("title<50")
    if not r.get("desc"): reasons.append("no meta")
    elif r["desc_len"] < 150: reasons.append("meta<150")
    if r["h1_count"] == 0: reasons.append("no H1")
    if r["ld_ok"] == 0: reasons.append("no LD")
    return "PASS" if not reasons else "FAIL"
passes = [r for r in data["results"] if status(r) == "PASS"]
print("passes:", len(passes))
for r in passes:
    print(r["slug"], r["title_len"], r["desc_len"], r["ld_types"], r.get("in_si"))

print("\n=== threshold counts ===")
for label, fn in [
    ("title 50-60", lambda r: 50 <= r["title_len"] <= 60),
    ("title >=50", lambda r: r["title_len"] >= 50),
    ("title >=60", lambda r: r["title_len"] >= 60),
    ("meta 150-160", lambda r: 150 <= r["desc_len"] <= 160),
    ("meta >=150", lambda r: r["desc_len"] >= 150),
    ("meta 0", lambda r: r["desc_len"] == 0),
    ("H1==1", lambda r: r["h1_count"] == 1),
    ("H1==0", lambda r: r["h1_count"] == 0),
    ("LD valid", lambda r: r["ld_ok"] > 0 and not r.get("ld_invalid")),
    ("canonical", lambda r: bool(r.get("canonical"))),
]:
    print(f"{label}: {sum(1 for r in data['results'] if fn(r))}")

print("\n=== SI details ===")
si_raw = json.load(open(os.path.join(base, "content", "search-index.json"), encoding="utf-8-sig"))
si = {p["slug"]: p for p in si_raw["pages"]}
print("SI entries:", len(si))
print("SI titles with &amp;:", sum(1 for p in si_raw["pages"] if "&amp;" in p["title"]))
print("SI desc len min/avg/max:", min(len(p.get("description","")) for p in si_raw["pages"]), round(sum(len(p.get("description","")) for p in si_raw["pages"])/len(si_raw["pages"]),1), max(len(p.get("description","")) for p in si_raw["pages"]))
print("SI pages not in local:", set(si) - set(res))
print("local not in SI:", len(set(res) - set(si)))
# compare SI description to live where present
match = 0
mism = []
for s, r in res.items():
    if s in si:
        sd = si[s].get("description","")
        if sd == r.get("desc"):
            match += 1
        else:
            mism.append((s, len(sd), r.get("desc_len")))
print("SI desc == live desc:", match, "mismatch:", len(mism))
print("first mismatches:", mism[:5])
