import os
p = "_seo_audit_5cd66aa1_fresh.md"
s = open(p, encoding="utf-8").read()
print("chars", len(s), "lines", s.count("\n") + 1)
print("full-table data rows:", s.count("\n| /") + s.count("\n| page"))
print("issue rows:", s.count("| no meta description |") + s.count("| no H1 |") + s.count("soft 404 (homepage body)"))
print("tail:")
print("\n".join(s.splitlines()[-12:]))
