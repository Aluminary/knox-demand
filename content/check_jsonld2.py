import json

rows = json.load(open("content/audit_rows2.json"))

# Check for the malformed URL pattern in JSON-LD (double https)
print("=== JSON-LD URL check (double https) ===")
cnt = 0
for r in rows:
    for t in r["jsonld_types"]:
        if "https://https://" in r.get("jsonld_types", "") or r.get("jsonld_types") == "Organization":
            # check raw? we only stored types
            pass
# We only stored types, not full JSON-LD. Let me spot-check the raw pages via curl
print("Spot-checking homepage JSON-LD from live site...")
