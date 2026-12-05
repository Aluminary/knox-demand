#!/usr/bin/env python3
"""Print the 34 problem rows as a pipe-safe markdown table."""
import json

rows = json.load(open("_audit_run/knox_audit_2026-12-05.json", encoding="utf-8"))


def ok(r):
    return not r["soft_404"] and bool(r["meta"]) and bool(r["h1"]) and r["ld_blocks"] > 0 and not r["broken_host"]


def esc(s):
    return (s or "—").replace("|", "\\|").replace("\n", " ")


bad = [r for r in rows if not ok(r)]
print("non-OK total:", len(bad))
print()
print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in sorted(bad, key=lambda x: x["page"]):
    http = "308→200" if r["http"] == "308" else "200"
    st = []
    if r["soft_404"]:
        st.append("SOFT-404")
    if not r["meta"]:
        st.append("no meta")
    if not r["h1"]:
        st.append("no H1")
    if r["broken_host"]:
        st.append(f"broken host ×{r['broken_host']}")
    print(f'| {r["page"]} | {http} | {esc(r["title"])} | {esc(r["h1"])} | '
          f'{"yes" if r["meta"] else "MISSING"} | {esc(r["schema"])} | {"; ".join(st)} |')