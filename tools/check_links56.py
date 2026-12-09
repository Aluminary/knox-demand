import os, re

root = "content"
retired = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        retired.add(l.split()[0].lstrip("/"))

cands = """page86_appliances-appliance-repair-tips.html
page94_appliances-appliance-repair-guide.html
page82_appliances-appliance-repair.html
page134_appliances-appliance-repair.html
page146_appliances-appliance-repair-guide.html
page84_appliances-appliance-repair-near-me.html
page90_appliances-appliance-repair-checklist.html
page96_appliances-appliance-repair-cost.html
page98_appliances-appliance-repair-services.html
page109_repair-service-repair-service-providers.html
page111_repair-service-repair-service-near-me.html
page174_help-help-repair.html
page194_fix-fix-repair.html
page114_services-service.html""".split()

for c in cands:
    ok = os.path.exists(os.path.join(root, c)) and c not in retired
    print(("OK  " if ok else "BAD "), c, "| exists:", os.path.exists(os.path.join(root, c)),
          "| retired:", c in retired)