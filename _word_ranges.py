import json, re

content = json.load(open("_content_audit.json"))
print("pages over 500 words:")
for r in sorted(content, key=lambda x: -x["words"])[:10]:
    print(f"  {r['words']:4} {r['path']}")

core = [r for r in content if re.match(r"^page(0[1-9]|1[0-8])[_/-]", r["path"]) and "page08" not in r["path"]]
print("\ncore pages (01-07, 09-18):", len(core))
print("word range:", min(r["words"] for r in core), max(r["words"] for r in core))
others = [r for r in content if r not in core]
print("others:", len(others), "word range:", min(r["words"] for r in others), max(r["words"] for r in others))
print("others under 200:", sum(1 for r in others if r["words"] < 200))