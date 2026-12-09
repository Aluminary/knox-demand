import os, re, subprocess

for f in ["page113_maintenance-maintenance.html", "page133_handyman-handyman.html"]:
    print(f, "exists:", os.path.exists(os.path.join("content", f)))

# link check on the files changed in batch73
def check_links(fname):
    t = open(os.path.join("content", fname), encoding="utf-8").read()
    links = re.findall(r'href="(/[^"#]*|[^"#]*\.html[^"#]*)"', t)
    broken = []
    for l in links:
        if l.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
            continue
        p = l.lstrip("/")
        if not p.endswith(".html"):
            p += ".html"
        if not os.path.exists(os.path.join("content", p)):
            broken.append(l)
    print(f"{fname}: links={len(links)} broken={sorted(set(broken))[:5]}")

for f in ["about.html", "privacy.html", "page11-lawn.html", "page33_hvac-duct-repair.html",
          "page36_hvac-furnace-repair.html"]:
    check_links(f)