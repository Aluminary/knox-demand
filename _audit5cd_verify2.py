import re
s = open("_seo_audit_5cd66aa1_fresh.md", encoding="utf-8").read()
start = s.index("## Full page table")
end = s.index("## Data files")
section = s[start:end]
rows = [ln for ln in section.splitlines() if ln.startswith("| /") or ln.startswith("| page")]
print("full table rows:", len(rows))
print("unique paths:", len({ln.split("|")[1].strip() for ln in rows}))
print("OK rows:", section.count("| OK |"))
print("issue rows:", len(rows) - section.count("| OK |"))
